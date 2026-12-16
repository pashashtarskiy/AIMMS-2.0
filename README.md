# AIMMS 2.0

**Advanced AI Music & Media Marking Standard · Music profile · Draft 1**

[Русский](#русский) · [English](#english) · [Формат / Format](FORMAT.md) · [Переход / Migration](MIGRATION.md) · [MIT](LICENSE)

## Русский

Как описать музыканта, который сыграл партию через нейроинтерфейс, а ИИ переводил команды в MIDI? В [примере сессии](examples/session.json) исполнителем остаётся человек. Для этой партии отмечено декодирование с ИИ, а генеративный вклад отмечен отдельно как отсутствующий. У второй партии другой участник и свой выбор раскрытия.

AIMMS ведёт переносимую запись о происхождении музыкальной работы. Она связывает произведения, записи и конкретные действия участников. Формат работает автономно. Аккаунт, облако, KRYPTON, Creative Passport и регистрация в AI-Universe не требуются. Многопрофильная история замысла и версий может ссылаться на эту музыкальную запись.

**Готово в черновике.** Схема JSON, примеры, локальная проверка, запись и выборочный экспорт. [Минимальный пример](examples/minimal.json) не сообщает об использовании нейроинтерфейса. В [выборочном экспорте](examples/selected.json) соответствующие данные оставлены только у одного исполнителя. Всё в примерах вымышлено.

**Границы.** Участник сообщает о собственном вкладе. Проверка структуры не удостоверяет личность, согласие, статус прав или художественную ценность. Применение вспомогательной технологии само по себе не определяет авторство или доли. До публикации проверь весь набор сведений и разрешения всех затронутых лиц. Интеграции с устройствами, платформами и отраслевыми форматами пока только обсуждаются.

## English

How do you describe a musician playing a part through a neural interface while AI translates commands into MIDI? In the [session example](examples/session.json) the performer is a person. The part declares AI decoding and separately reports no generative contribution. A second part has a different participant and a separate disclosure choice.

AIMMS is a portable record of music provenance. It connects works, recordings and individual contributions. It works independently, with no account, cloud, KRYPTON, Creative Passport or AI-Universe registration required. A broader account of intent and revisions can reference this music record.

**Available in this draft.** JSON Schema, examples, offline validation, writing and selective export. The [minimal example](examples/minimal.json) says nothing about neural interface use. The [selected export](examples/selected.json) keeps such data for just one performer. All examples are fictional.

**Limits.** Participants declare their own contributions. Structural checks cannot verify identity, consent, rights or artistic value. Assistive technology alone determines neither authorship nor shares. Review the entire record and permissions of affected participants before sharing. Device, platform and industry format integrations are proposals.

## Проверка / Quick check

Python 3.10+ · стандартная библиотека · standard library only

```sh
python -B -m unittest -v
python -B aimms.py check examples/session.json
python -B aimms.py export examples/session.json public.json
```

Команда экспорта создаёт новый файл, по умолчанию исключая все поля нейроинтерфейса. Остальные сведения сохраняются. [Порядок выбора и проверки](FORMAT.md).

Export creates a new file and omits every neural interface field by default. It retains other information. [Selection and review procedure](FORMAT.md).

## Авторство и использование / Credit and use

Pasha Shtarskiy — founder and author; developed in collaboration with Eli (ChatGPT) and contributing AI systems.

Признание вклада ИИ не устанавливает юридического соавторства. Лицензия MIT распространяется на материалы этого проекта в пределах прав автора. Права на описываемые произведения, записи, голоса и данные участников оформляются отдельно.

AI credit does not establish legal co-authorship. The MIT license covers project materials within the author's rights. Rights in described works, recordings, voices and participant data are separate.
