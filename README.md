## Install dependencies

With `uv` installed, run these commands from the repository root. The virtual environment uses Python 3.12 to match the Lambda container.

```shell
uv venv --python 3.12
source .venv/bin/activate
uv pip install -r requirements.txt
```

## Build the CloudFormation template

From the repository root, with the virtual environment active, run:

```shell
python stack.py
```

The script writes `telegram-bot-template.json` to the repository root. Template generation runs locally and requires no AWS credentials.

## How to set-up Telegram webhook

```shell
curl -GET https://api.telegram.org/bot{BOT_TOKEN}/setWebhook?url={FUNCTION_URL}
```
