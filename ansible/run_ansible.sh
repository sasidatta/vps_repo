#!/bin/bash

# Load .env file from parent directory
if [ -f ../.env ]; then
  echo "Loading environment variables from ../.env"
  # This exports variables from .env to the current shell environment
  # It filters out lines starting with # (comments)
  export $(grep -v '^#' ../.env | xargs)
else
  echo "Error: ../.env file not found."
  exit 1
fi

# Run ansible-playbook with the new YAML inventory
ansible-playbook -i inventory.yml playbook.yml "$@"
