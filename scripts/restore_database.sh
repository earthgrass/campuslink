#!/usr/bin/env sh
set -eu

if [ "$#" -ne 1 ]; then
  echo "Usage: $0 <backup.sql.gz>" >&2
  exit 1
fi

backup_file="$1"
if [ ! -f "${backup_file}" ]; then
  echo "Backup file not found: ${backup_file}" >&2
  exit 1
fi

gzip -dc "${backup_file}" | docker compose exec -T postgres sh -c 'psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
echo "Database restore completed from: ${backup_file}"

