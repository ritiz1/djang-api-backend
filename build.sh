#!/usr/bin/env bash
# Exit on error
set -o errexit

# Install dependencies
pip install -r requirements.txt

# Convert static assets
python manage.py collectstatic --no-input

# Apply database migrations
python manage.py migrate



# The Hack: Try to create user, but catch the error if it already exists
python manage.py createsuperuser --no-input || true