# Музыкальный профиль / Music profile

[Обзор / Overview](README.md) · [JSON Schema 2020-12](aimms.schema.json) · [CLI](aimms.py)

## Русский

### Объекты и происхождение

Один файл UTF-8 JSON описывает редакцию музыкальных метаданных. `format` равен `aimms/2.0-draft.1`, `revision` — положительный номер, `view` — рабочее представление `working` или производное `public`. Это первая проверяемая редакция профиля в данном репозитории. Предложения по прежним тегам разобраны [отдельно](MIGRATION.md).

1. `works` содержит произведения. Необязательные `recordings` связывают записи с одним или несколькими произведениями. Идентификаторы локальные. Для синтетического примера одна работа звучит в двух записях.
2. `contributions` перечисляет отдельные вклады с собственным ID, участником, типом участника, этапом и ссылкой `target` на работу или запись. Один человек может делать несколько партий. Для каждого этапа формируй отдельную запись. Внешний идентификатор участника не нужен. При смене аудитории проверь возможность сопоставления псевдонимов.
3. `generative_ai` и `assistive_ai` — независимые заявления о генерации и помощи на этом этапе. Декодирование описывается только внутри конкретного применения интерфейса. Если поле пропущено, сведений нет. Доля прав, наличие генерации и согласие из технического способа ввода не вычисляются.
4. Внешний Creative Passport может хранить замысел, исходники, отвергнутые решения и журнал редакций. В нём можно сопоставить музыкальную запись с номером редакции, локальными ID и отпечатком файла соответствующей аудитории. Не дублируй историю в двух редактируемых источниках. Автоматической синхронизации, подписания и внешней проверки нет. При изменении фактов создай следующую редакцию и сохрани прежнюю отдельно.

### Добровольное заявление

На вкладе человека `neurointerface` наследует участника, этап и цель родительской строки. Минимальная форма — `{"status":"used"}`. Если нужны подробности, `uses` содержит одну или несколько функций. Для каждой обязательна `role`. Возможны исполнение, управление инструментом, выбор, редактирование и управление звуком. Выход `output` и статус `ai_decoding` необязательны. Варианты перечислены в схеме. Объявление уровня произведения указывает только статус и `declared_by` — участника, связанного с этой работой. Это самостоятельная декларация. Её нельзя автоматически распространить на каждую партию.

| Значение | Смысл |
|---|---|
| поле отсутствует | Нет сведений в этом представлении |
| used | Участник сообщает об использовании. Подробности добровольны |
| not_used | Явно заявлено отсутствие использования |
| unknown | Статус неизвестен |
| undisclosed | Участник явно предпочёл не раскрывать статус |

При трёх последних значениях список применений запрещён даже пустым. Не допускается общий `not_used` при явном `used` в связанном вкладе. Схема закрывает неизвестные поля. Проверка Python дополнительно сверяет уникальность ID, тип участника, принадлежность декларации и ссылки. Для реальных сведений нельзя кодировать в ID сигналы, биометрию, медицинские факты, идентификаторы устройств, ссылки или хеши таких данных. Выбери независимые локальные номера.

### Выдача

Команда `write` сохраняет полную проверенную рабочую запись. Для раскрытия применяй `export`. Исходные данные должны быть заранее отобраны для этой аудитории. Все поля, кроме `neurointerface`, сохраняются. Даже псевдонимы и сочетания этапов могут быть узнаваемыми.

Получив явное разрешение участника на конкретную редакцию, запись, состав деталей и аудиторию, оператор передаёт один `--include` на каждую разрешённую запись. Селектор состоит из отпечатка исходного документа, ID участника и ID вклада либо работы. Он выбирает все подробности данной записи вместе. Для раскрытия только факта подготовь отдельную редакцию без деталей и заново согласуй её. Неизвестный селектор блокирует выдачу. При повторном экспорте выбор сбрасывается. Селектор не доказывает согласие. Проверка личности, отзывов и срока действия остаётся у оператора. Команды ничего не публикуют.

## English

### Entities and provenance

One UTF-8 JSON file describes a revision of music metadata. The format is `aimms/2.0-draft.1`, the revision is a positive integer and the view is either `working` or a derived `public` view. This is the first testable profile draft in this repository. See [migration notes](MIGRATION.md) for historical tags.

1. `works` lists musical works. Optional `recordings` relate each recording to one or more works. IDs are local. The fictional session includes two recordings of one work.
2. Each row in `contributions` specifies a contribution ID, participant, actor kind, stage and `target` work or recording. One person can perform several parts. Give each stage its own contribution. No outside participant ID is needed. Assess linkability of aliases across audiences.
3. `generative_ai` and `assistive_ai` independently describe generation and assistance at this stage. Record decoding only inside an interface use. Missing fields carry no information. Never infer rights shares, generation or consent from the input method.
4. An external Creative Passport can preserve intent, source materials, rejected choices and a revision log. It can reference the revision, local IDs and file digest for the intended audience. Maintain one authoritative history. Synchronization, signing and independent verification are outside this implementation. Increment the revision for changed facts and retain earlier versions separately.

### Optional declaration

On a person's contribution, `neurointerface` inherits actor, stage and target. The minimum form is `{"status":"used"}`. Optional `uses` contains one or more entries. Each specifies a `role` such as performance, instrument control, selection, editing or sound control. Output and `ai_decoding` are optional. See the schema for exact values. A work-level declaration identifies its status and `declared_by`, a person linked to that work. It makes no assertion about every part.

| Value | Meaning |
|---|---|
| absent | No information in this view |
| used | Use declared, details optional |
| not_used | Explicit negative declaration |
| unknown | Status unknown |
| undisclosed | Express decision to withhold status |

The last three prohibit even an empty uses list. A work-level negative cannot coexist with explicit use in a linked contribution. The schema rejects unknown fields. Python also checks unique IDs, actor kind, declarant scope and references. Never encode signals, biometrics, health data, device identifiers, private links or hashes of such data in IDs. Allocate unrelated local numbers.

### Disclosure

Use `write` for a complete validated copy and `export` for disclosure. Preselect all other information for the audience. All fields except `neurointerface` survive. Even aliases or patterns of participation can be identifying.

Obtain the participant's explicit permission for the revision, record, details and audience. Pass one `--include` per authorized record. A selector combines the source document fingerprint, actor ID and contribution or work ID. Selection includes all details of that record together. To disclose only the fact, prepare a revision without details and renew permission. Unknown selectors stop the export. Selection resets on each export. A selector is not evidence of consent. The operator checks identity, revocation and expiry. No command publishes anything.

## Пример / Example · PowerShell

```powershell
python -B aimms.py write examples/session.json working-copy.json
$hash = python -B aimms.py check examples/session.json
python -B aimms.py export examples/session.json selected-copy.json --include "${hash}:actor-01:part-01"
```

Сверь структуру с [ожидаемым результатом](examples/selected.json). Каждому запуску нужен новый выходной путь. Вход не более 2 000 000 байт. Повторные ключи запрещены. Отпечаток вычисляется по локальной сериализации Python с сортировкой ключей и без пробелов. Он привязывает выбор к данным в данной программе. Передача отпечатка исходной рабочей копии получателю не требуется.

Compare with the [expected result](examples/selected.json). Use fresh output paths. Inputs are limited to 2,000,000 bytes. Duplicate keys are invalid. The fingerprint uses this reader's compact Python JSON serialization with sorted keys. It binds a selection locally. Recipients do not need the source working copy's fingerprint.
