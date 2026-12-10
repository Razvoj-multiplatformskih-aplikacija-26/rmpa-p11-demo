#!/bin/sh
set -e
cd "$(dirname "$0")/.."
cp podaci/jelovnik_9h.json podaci/jelovnik.json
python3 tool/api_jelovnik.py podaci/jelovnik.json &
API=$!
trap 'kill $API' EXIT
sleep 1
cd jaspr_rezimi
dart pub get
sed -i.bak 's/^  mode: .*/  mode: static/' pubspec.yaml && rm pubspec.yaml.bak
rm -rf build && jaspr build 2>&1 | tee ../logs/rezimi_build_static.log
rm -rf ../build_ssg && cp -R build/jaspr ../build_ssg
sed -i.bak 's/^  mode: .*/  mode: server/' pubspec.yaml && rm pubspec.yaml.bak
rm -rf build && jaspr build 2>&1 | tee ../logs/rezimi_build_server.log
rm -rf ../build_ssr && cp -R build/jaspr ../build_ssr
sed -i.bak 's/^  mode: .*/  mode: static/' pubspec.yaml && rm pubspec.yaml.bak
cd ../jaspr_rezimi_client
dart pub get
rm -rf build && jaspr build 2>&1 | tee ../logs/rezimi_build_client.log
rm -rf ../build_csr && cp -R build/jaspr ../build_csr
