# XVLESS — генерация VLESS + Reality ссылок (публично)

Этот репозиторий **только** показывает, как формируется ссылка VLESS + Reality.
Он **не** содержит приватных данных сервера, токенов или деталей инфраструктуры.

## Что это показывает
- Клиент использует параметры **VLESS + Reality** в share‑ссылке
- Reality обеспечивает шифрование транспорта и безопасное рукопожатие между клиентом и сервером
- Ссылка не раскрывает ваши приватные данные и не содержит ключей, позволяющих читать трафик
- В коде показан принцип генерации ссылок: бот — это инструмент, который создаёт VLESS‑ссылку для сервера
  (в будущем можно подключать личные серверы и генерировать ссылки для них)

## Чего здесь НЕТ
- Нет IP/доменных имён реальных серверов
- Нет приватных ключей
- Нет X‑UI endpoints
- Нет кода бота или продуктовой логики

## Как устроена ссылка
Ссылка имеет формат:

```
vless://<UUID>@<HOST>:<PORT>?type=tcp&security=reality&pbk=<PUBLIC_KEY>&fp=chrome&sni=<SERVER_NAME>&sid=<SHORT_ID>&spx=/#[remark]
```

Ключевые параметры:
- `pbk` — публичный ключ сервера (его можно публиковать)
- `sid` — short id для Reality
- `sni` — имя сервера для TLS‑рукопожатия
- `fp` — TLS‑fingerprint (например, `chrome`)

## Пример использования

```
python3 generate_link.py \
  --uuid "00000000-0000-0000-0000-000000000000" \
  --host "example.com" \
  --port 443 \
  --public-key "PUBLIC_KEY_HERE" \
  --short-id "SHORTID" \
  --server-name "example.com" \
  --remark "XVLESS"
```

Или через переменные окружения:

```
export VLESS_UUID="00000000-0000-0000-0000-000000000000"
export VLESS_HOST="example.com"
export VLESS_PORT="443"
export VLESS_PBK="PUBLIC_KEY_HERE"
export VLESS_SID="SHORTID"
export VLESS_SNI="example.com"
python3 generate_link.py
```

## License
MIT
