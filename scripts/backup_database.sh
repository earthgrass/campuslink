#!/usr/bin/env sh
set -eu

backup_dir="${BACKUP_DIR:-backups}"
timestamp="$(date +%Y%m%d_%H%M%S)"
backup_file="${backup_dir}/campuslink_${timestamp}.sql.gz"

mkdir -p "${backup_dir}"
docker compose exec -T postgres sh -c 'pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB"' | gzip > "${backup_file}"
echo "Database backup created: ${backup_file}"

