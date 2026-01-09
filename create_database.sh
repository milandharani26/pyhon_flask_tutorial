#!/bin/bash
# Script to create the auth_app database

# Use full path to MySQL if not in PATH
MYSQL_PATH="/usr/local/mysql/bin/mysql"
if [ ! -f "$MYSQL_PATH" ]; then
    MYSQL_PATH="mysql"
fi

$MYSQL_PATH -u root -padmin@123 -e "CREATE DATABASE IF NOT EXISTS auth_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
echo "Database 'auth_app' created successfully!"
