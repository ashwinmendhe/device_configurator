from rest_framework import serializers
from .models import software_version


class software_versionSerializer(serializers.ModelSerializer):
    # # Format datetime fields
    # last_CE_timestamp = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S", required=False, allow_null=True)
    # current_CE_timestamp = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S", required=False, allow_null=True)
    # last_FE_timestamp = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S", required=False, allow_null=True)
    # current_FE_timestamp = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S", required=False, allow_null=True)
    # last_BE_timestamp = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S", required=False, allow_null=True)
    # current_BE_timestamp = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S", required=False, allow_null=True)

    class Meta:
        model = software_version
        fields = [
            'id', 'uuid',
            'tenant_name', 'location', 'controller', 'controller_id',
            'last_CE', 'last_binary', 'last_CE_timestamp',
            'current_CE','current_binary', 'current_CE_timestamp',
            'last_FE', 'last_FE_timestamp',
            'current_FE', 'current_FE_timestamp',
            'last_BE', 'last_BE_timestamp',
            'current_BE', 'current_BE_timestamp',
            'additional_field1', 'additional_field2', 'additional_field3'
        ]

        # Dynamically allow null/blank for all fields except id and uuid
        extra_kwargs = {
            field: {
                'required': False,
                'allow_null': True
            }
            for field in fields if field not in ['id', 'uuid']
        }

