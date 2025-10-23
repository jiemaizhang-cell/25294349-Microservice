#!/bin/bash
set -e

HOST="$1"
USER="$2"
DB="$3"
shift 3
CMD="$@"

echo "Waiting for PostgreSQL at $HOST..."

until PGPASSWORD=$DB_PASSWORD psql -h "$HOST" -U "$USER" -d "$DB" -c '\q' 2>/dev/null; do
  echo "Postgres is unavailable - sleeping 2s"
  sleep 2
done

echo "Postgres is up, running command: $CMD"

exec $CMD