#!/usr/bin/env bash
# エラーが発生したら即座に停止する
set -o errexit

pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate
