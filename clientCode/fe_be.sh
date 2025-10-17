#!/bin/bash

declare -A FE_BE_MAP

# Tenant FE BE
FE_BE_MAP["hotstar"]="2.8.1.beta14 2.6.135"
FE_BE_MAP["hotstarstaging"]="2.8.1.beta14 2.6.135"
FE_BE_MAP["hotstardev"]="2.6.96.beta6 2.6.123"
FE_BE_MAP["hotstarperf"]="2.6.103 2.6.129"
FE_BE_MAP["hscare"]="2.6.97 2.6.125"
FE_BE_MAP["gpay"]="2.6.100 2.6.125"
FE_BE_MAP["gpaystaging"]="2.8.0 'feature/pause & resume'"
FE_BE_MAP["icici"]="2.8.1.beta5 2.6.134"
FE_BE_MAP["icicipoc"]="2.6.104 Cors-origin"
FE_BE_MAP["phonepe"]="2.6.103 2.6.129"
FE_BE_MAP["uob"]="2.6.104 2.6.129"
FE_BE_MAP["mozark"]="2.8.1.beta14 2.6.135"
FE_BE_MAP["integration"]="2.8.1.beta14 device-state-create"
FE_BE_MAP["spnlr"]="2.8.1.beta4 2.6.129"
FE_BE_MAP["spn"]="2.6.97 2.6.125"
FE_BE_MAP["fcc"]="2.8.1.beta4 2.6.129"
FE_BE_MAP["fccstaging"]="2.8.1.beta4 2.6.129"
FE_BE_MAP["digitallife"]="2.6.102 2.6.126"

# Loop through tenants
for tenant in "${!FE_BE_MAP[@]}"; do
    values=(${FE_BE_MAP[$tenant]})
    FE=${values[0]}
    BE=${values[1]}
    
    echo "Running for tenant: $tenant, FE: $FE, BE: $BE"
    python3 client_FE_BE.py --tenant "$tenant" --FE "$FE" --BE "$BE"
done