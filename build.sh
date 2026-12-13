#!/usr/bin/env bash
# エラーが発生したら即座に停止する
set -o errexit

pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate
# 管理ユーザーが存在しない場合のみ自動作成する
python manage.py createsuperuser --no-input --username ywakaba --email ywakab@example.com || true
