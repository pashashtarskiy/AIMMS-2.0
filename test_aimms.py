"""Synthetic fixtures only. Run python -B -m unittest -v from this directory."""
import copy
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import aimms

ROOT = Path(__file__).resolve().parent


def example(name):
    return aimms.loads((ROOT / "examples" / (name + ".json")).read_bytes())


class Profile(unittest.TestCase):
    def setUp(self):
        self.doc = example("session")
        self.parts = self.doc["contributions"]
        self.claim = self.parts[0]["neurointerface"]
        self.key = aimms.fingerprint(self.doc)

    def test_absence_survives(self):
        record = example("minimal")
        self.assertNotIn("neurointerface", aimms.loads(aimms.dumps(record))["contributions"][0])
        self.assertNotIn("generative_ai", record["contributions"][0])

    def test_four_minimal_claims(self):
        for status in ("used", "not_used", "unknown", "undisclosed"):
            self.parts[1]["neurointerface"] = {"status": status}
            self.assertEqual(aimms.loads(aimms.dumps(self.doc)), self.doc)

    def test_decoding_is_independent(self):
        first = self.parts[0]
        self.assertEqual(self.claim["uses"][0]["output"], "MIDI")
        self.assertEqual(self.claim["uses"][0]["ai_decoding"], "used")
        self.assertEqual(first["generative_ai"], "not_used")
        del first["generative_ai"]
        self.assertNotIn("generative_ai", aimms.loads(aimms.dumps(self.doc))["contributions"][0])

    def test_multiple_uses(self):
        self.claim["uses"].append({"role": "sound_control", "ai_decoding": "not_used"})
        self.assertEqual(self.doc, aimms.loads(aimms.dumps(self.doc)))

    def test_conflicting_status(self):
        for status in ("not_used", "unknown", "undisclosed", "yes", None):
            self.claim["status"] = status
            with self.assertRaises(ValueError):
                aimms.dumps(self.doc)

    def test_work_conflict(self):
        self.doc["works"][0]["neurointerface"]["status"] = "not_used"
        with self.assertRaises(ValueError):
            aimms.validate(self.doc)

    def test_bad_links_and_duplicates(self):
        for field, value in (("id", "part-02"), ("target", "work-99"),
                             ("actor_kind", "system"), ("participant", "device-01")):
            doc = copy.deepcopy(self.doc)
            doc["contributions"][0][field] = value
            with self.assertRaises(ValueError):
                aimms.validate(doc)
        self.doc["recordings"][0]["works"] = ["work-02"]
        with self.assertRaises(ValueError):
            aimms.validate(self.doc)

    def test_no_sensitive_fields(self):
        for name in ("raw_signal", "biometrics", "medical", "device_id", "private_url",
                     "signal_hash", "notes", "consent_proof", "rights"):
            for item in (self.doc, self.doc["works"][0], self.parts[0],
                         self.claim, self.claim["uses"][0]):
                item[name] = "sentinel"
                with self.assertRaises(ValueError):
                    aimms.project(self.doc, [self.key + ":actor-01:part-01"])
                del item[name]
        self.claim["uses"][0]["role"] = "https://invalid.example/private"
        with self.assertRaises(ValueError):
            aimms.project(self.doc)

    def test_default_and_reexport(self):
        for doc in (self.doc, example("selected")):
            raw = aimms.dumps(aimms.project(doc))
            for term in (b"neurointerface", b"ai_decoding", b"instrument_control", b"MIDI"):
                self.assertNotIn(term, raw)
        self.assertEqual(aimms.fingerprint(self.doc), self.key)

    def test_selected_only(self):
        public = aimms.project(self.doc, [self.key + ":actor-01:part-01"])
        self.assertEqual(public, example("selected"))
        self.assertEqual(aimms.dumps(public).count(b'"neurointerface"'), 1)
        self.assertEqual(public["contributions"][1]["generative_ai"], "used")
        self.assertNotIn("neurointerface", public["works"][0])

    def test_work_only(self):
        public = aimms.project(self.doc, [self.key + ":actor-01:work-01"])
        self.assertIn("neurointerface", public["works"][0])
        self.assertNotIn("neurointerface", str(public["contributions"]))

    def test_wrong_actor_or_outdated_selector(self):
        for suffix in ("actor-02:part-01", "actor-01:part-99", "actor-02:work-01"):
            with self.assertRaises(ValueError):
                aimms.project(self.doc, [self.key + ":" + suffix])
        self.doc["revision"] += 1
        with self.assertRaises(ValueError):
            aimms.project(self.doc, [self.key + ":actor-01:part-01"])

    def test_no_duplicate_keys_or_wrong_format(self):
        for raw in (b'{"status":"used","status":"not_used"}', b'{"value":NaN}'):
            with self.assertRaises(ValueError):
                aimms.parse(raw)
        self.doc["format"] = "aimms/3"
        with self.assertRaises(ValueError):
            aimms.dumps(self.doc)

    def test_legacy_is_inspection_only(self):
        for raw, form in [(b'{"human_contribution":["lyrics"],"other":"private"}', "preview"),
                          (b'{"ai_involvement":"HC"}', "brief"),
                          (b'{"ai_music_metadata":{"voice_model":{"consent_status":"withdrawn"}}}',
                           "technical-json"),
                          (b'<TrackMetadata><AI_Music_Metadata/></TrackMetadata>', "technical-xml")]:
            result = aimms.inspect_v1(raw)
            self.assertEqual(result["form"], form)
            self.assertEqual(result["sha256"], hashlib.sha256(raw).hexdigest())
            self.assertEqual(result["status"], "review_required")
            self.assertNotIn("private", str(result))
            with self.assertRaises(ValueError):
                aimms.loads(raw)

    def test_ambiguous_or_unsafe_legacy(self):
        for raw in (b'{"ai_involvement":"AA","ai_music_metadata":{}}',
                    b'<!DOCTYPE a><TrackMetadata><AI_Music_Metadata/></TrackMetadata>'):
            with self.assertRaises(ValueError):
                aimms.inspect_v1(raw)

    def test_cli_round_trip_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            source = ROOT / "examples/session.json"
            dest = Path(folder) / "copy.json"
            out = Path(folder) / "out.json"

            def run(*args):
                return subprocess.run([sys.executable, "-B", ROOT / "aimms.py", *args],
                                      capture_output=True, check=False)

            self.assertEqual(run("write", source, dest).returncode, 0)
            self.assertNotEqual(run("write", source, dest).returncode, 0)
            self.assertEqual(aimms.loads(dest.read_bytes()), self.doc)
            self.assertEqual(run("check", dest).stdout.decode().strip(), self.key)
            self.assertEqual(run("export", dest, out).returncode, 0)
            self.assertNotIn(b"neurointerface", out.read_bytes())
            chosen = Path(folder) / "chosen.json"
            self.assertEqual(run("export", dest, chosen, "--include",
                                 self.key + ":actor-01:part-01").returncode, 0)
            self.assertEqual(aimms.loads(chosen.read_bytes()), example("selected"))


if __name__ == "__main__":
    unittest.main()
