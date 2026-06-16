#!/usr/bin/env python3
"""
OT Hunting Test File
Use this file to tune the custom regex profiles in your ot-rules.toml file.
"""

# ============================================================================
# RULE 1 TEST: ics-project-backups
# (Should trigger rules tracking project/backup file extensions)
# ============================================================================
PLC_BACKUP_TARGET_1 = "S3://muni-water-backups/production_main_2026.apa"  # Rockwell Automation Studio 5000 / FactoryTalk
PLC_BACKUP_TARGET_2 = (
    "/var/lib/tftp/siemens/s7_west_booster.S7P"  # Siemens Step 7 Project
)
PLC_BACKUP_TARGET_3 = (
    "./integrator_drops/schneider_quantum_v1.xef"  # Schneider Electric Unity Pro
)

# NEGATIVE TEST: Standard web/dev backups should NOT trigger your OT rule
VALID_DEV_BACKUP = "cp config.json config.json.bak"


# ============================================================================
# RULE 2 TEST: ot-protocol-strings
# (Should trigger on plaintext industrial protocol connection configurations)
# ============================================================================
class ModbusGateway:
    def __init__(self):
        # Trigger case: clear definition of protocol variables linked to assets
        self.protocol = "modbus_tcp"
        self.port = 502
        self.device_type = "Schneider Modicon"


# TRIGGER CASE: Explicit telemetry bridges linking IT platforms to raw protocols
CIP_CONNECTION_STRING = "cip://192.168.42.10:44818/rslinx/main_plc"
DNP3_OUTSTATION_CONFIG = "dnp3_bind_addr = 10.10.25.4"

# NEGATIVE TEST: Standard IT database variables should not trigger an OT specific rule
DATABASE_URI = "postgresql://db_user:password@localhost:5432/metrics"


# ============================================================================
# RULE 3 TEST: vendor-software-leaks
# (Should trigger on references to high-risk or targeted industrial environments)
# ============================================================================
def initialize_hmi():
    # Targeted environments often discovered via documentation or deployment scripts
    environment = "VTScada"
    deployment = "FactoryTalk View SE"
    platform = "Unitronics Vision"
    print(f"Deploying core runtime on {environment} and {deployment}")


# NEGATIVE TEST: Common software platforms
STANDARD_ENV = "Running on Ubuntu Linux with Nginx"


# ============================================================================
# RULE 4 TEST: hmi-users
# (Should trigger on default or hardcoded operator/engineering credentials)
# ============================================================================
# Common physical HMI / Scada deployment conventions
HMI_USER_1 = "operator = 'blue_pump_op!'"
HMI_USER_2 = "engineer:'Sup3r_V1s0ry_2026!'"
HMI_USER_3 = "scadaadmin: 'dontchange123'"

# NEGATIVE TEST: Standard enterprise application parameters
SYSTEM_USER = "db_admin = 'app_backend_service'"


# ============================================================================
# RULE 5 TEST: ics-asset-tags
# (Should trigger on ISA-5.1 industrial P&ID loop conventions)
# ============================================================================
# Automated loops bridging registers into engineering scripts
CHEMICAL_FEED_VALVE = "VLV-102"
RAW_WATER_FLOW_TRANSMITTER = "FIT-201"
HIGH_SERVICE_PUMP_3 = "01-PMP-3003"
WELL_FIELD_LEVEL_INDICATOR = "LIT-401"

# NEGATIVE TEST: Look-alike application keys or variable formats that should not trip ISA rules
AWS_REGION_CONVENTION = "us-west-2"
DOCKER_IMAGE_TAG = "nginx-1.25"
