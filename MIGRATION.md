# Происхождение и перенос / Provenance and migration

[Обзор / Overview](README.md) · [Поля / Fields](FORMAT.md)

## Русский

Название AIMMS охватывает несколько исторических представлений. Храни исходник отдельно с указанием редакции и его контрольной суммы. Черновик музыкального профиля вводит собственный идентификатор формата, чтобы читатель мог однозначно различить версии.

| Источник | Что сохранить и проверить |
|---|---|
| AIMMS 1.0, README | Название, создатель, роли, инструменты и заявление о лицензии. Уточнить, к какой работе или записи относится каждый вклад |
| Policy Brief, раздел 4 | Исходные обозначения участия человека и ИИ. Согласовать уровни и конкретные роли |
| Technical Standard, JSON раздел 2 | Вложенные роли, тип генерации, оценки и статус согласия. Неизвестные поля оставить в оригинале |
| Technical Standard, XML раздел 3 | Сохранить дерево и атрибуты. При отсутствии точного соответствия оставить вопрос открытым |
| Первый README AIMMS 2.0 | Эволюция замысла и разделение ролей переходят в историю и отдельные вклады. Старые обозначения сертификации и готовности прав не переносятся |

`python -B aimms.py inspect-v1 input.json` распознаёт признаки четырёх вариантов, включая ограниченное подмножество XML в UTF-8. Возвращает название варианта, SHA-256 исходных байтов и статус ручной проверки. Пользователь хранит исходный файл. При смешении признаков JSON обработка останавливается. У XML с декларациями DTD, комментариями и ссылками на сущности нет поддержки. Определение формы не подтверждает полноту или юридическую силу документа.

Миграция вручную. Сначала установи объект и редакцию, затем выдели по строке на участника и этап. Сохрани отдельный закрытый журнал сопоставлений и пропусков. HC, AA, AG, тип генерации и оценки процентов остаются историческими заявлениями. Из HC нельзя выводить отсутствие любой помощи ИИ. Без данных оставляй новый признак пустым. Не переноси доказательства согласия, голосовые модели, исходные запросы и частные ссылки в профиль. При отзыве или споре останови связанную поставку до пересмотра. Автоматического преобразования в обе стороны нет.

В планах — проверка связей с идентификаторами ISWC и ISRC, обмен по подходящим профилям DDEX и связывание доказательств происхождения через C2PA. Пригодность конкретной поставки проверяется отдельно. Этот черновик не записывает теги в медиафайлы.

## English

Several historical representations share the AIMMS name. Retain the source separately with its revision and digest. The music draft uses an explicit format identifier to distinguish versions.

| Source | Preserve and review |
|---|---|
| AIMMS 1.0 README | Title, creator, roles, tools and license statement. Determine the work or recording behind each contribution |
| Policy Brief, section 4 | Original human and AI involvement labels. Reconcile levels with actual roles |
| Technical Standard, JSON section 2 | Nested roles, generation type, estimates and consent status. Retain unknown fields in the original |
| Technical Standard, XML section 3 | Keep the tree and attributes. Defer ambiguous mappings |
| Initial AIMMS 2.0 README | Keep concept development in the history and role distinctions in contributions. Do not carry forward certification or rights clearance labels |

`python -B aimms.py inspect-v1 input.json` recognizes markers of the four v1 forms, including a limited UTF-8 XML subset. It returns a form label, SHA-256 of the original bytes and a review flag. The user retains the source file. Mixed JSON markers stop processing. XML DTDs, comments and entity references are unsupported. Recognition cannot establish completeness or legal effect.

Migration is manual. Identify the target and revision, then separate participants and stages into rows. Keep a private ledger of field mappings and omissions. Retain HC, AA, AG, generation type and percentage estimates as historical claims. HC alone does not exclude AI assistance. Omit unknown new fields. Keep consent evidence, voice models, prompts and private links outside this profile. Suspend affected deliveries for review if consent is withdrawn or disputed. Automatic conversion in either direction is unavailable.

Future work includes testing ISWC and ISRC links, appropriate DDEX exchange profiles and C2PA provenance bindings. Validate each delivery independently. This draft does not write tags into media.

## Источники / Sources

- [AIMMS 1.0 · November 2025 · pinned revision](https://github.com/pashashtarskiy/AIMMS/tree/7f22749f7a7181b63d3f4902891cb4a1fde67de0) · Pasha Shtarskiy, with GPT-5 credited in the Technical Standard. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Новое сопоставление составлено для обсуждения. Исходные документы не изменены. This is a new crosswalk for discussion. Original documents are unchanged.
- [AIMMS 2.0 · historical README](https://github.com/pashashtarskiy/AIMMS-2.0/blob/0b1cd83f9d047ae15757bd72cda14ab11a089052/README.md) · Pasha Shtarskiy · MIT.
