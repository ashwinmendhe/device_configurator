from .models import software_version
from .serializers import software_versionSerializer
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.exceptions import NotFound
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Max

# class SoftwareListCreate(ListCreateAPIView):
#     queryset = software_version.objects.all()
#     serializer_class = software_versionSerializer


class SoftwareListCreate(ListCreateAPIView):
    queryset = software_version.objects.all()
    serializer_class = software_versionSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['id', 'controller_id', 'uuid', 'tenant_name']

    def list(self, request, *args, **kwargs):
        tenant_name = request.query_params.get('tenant_name', None)
        tenant_name_controllers = request.query_params.get('tenant_name_controllers', None)

        # ✅ Case 1: if ?tenant_name= (blank) → list all unique tenant names
        if tenant_name == "":
            tenants = (
                software_version.objects
                .values_list('tenant_name', flat=True)
                .distinct()
            )
            return Response(list(tenants), status=status.HTTP_200_OK)

        # ✅ Case 2: if ?tenant_name_controllers=<tenant>
        if tenant_name_controllers:
            latest_per_controller = (
                software_version.objects
                .filter(tenant_name=tenant_name_controllers)
                .values('controller_id')
                .annotate(latest_CE_timestamp=Max('current_CE_timestamp'))
            )

            result = []
            for entry in latest_per_controller:
                latest_record = (
                    software_version.objects
                    .filter(
                        tenant_name=tenant_name_controllers,
                        controller_id=entry['controller_id'],
                        current_CE_timestamp=entry['latest_CE_timestamp']
                    )
                    .values(
                        'id',
                        'uuid',
                        'tenant_name',
                        'location',
                        'controller_id',
                        'current_CE',
                        'current_binary',
                        'current_FE',
                        'current_BE',
                        'current_CE_timestamp',
                        'current_FE_timestamp',
                        'current_BE_timestamp'
                    )
                    .first()
                )
                if latest_record:
                    result.append(latest_record)

            return Response(result, status=status.HTTP_200_OK)

        # ✅ Default case — use built-in filter behavior
        return super().list(request, *args, **kwargs)

class SoftwareRetrievUpdateDestroy(RetrieveUpdateDestroyAPIView):
    queryset = software_version.objects.all()
    serializer_class = software_versionSerializer

    def get_object(self):
        queryset = self.get_queryset()
        lookup_value = str(self.kwargs.get("pk"))

        # Try numeric id
        if lookup_value.isdigit():
            obj = queryset.filter(id=int(lookup_value)).first()
            if obj:
                return obj

        # Try uuid
        obj = queryset.filter(uuid=lookup_value).first()
        if obj:
            return obj

        # Try controller_id
        obj = queryset.filter(controller_id=lookup_value).first()
        if obj:
            return obj
        
        # Try tenant_name
        obj = queryset.filter(tenant_name=lookup_value).first()
        if obj:
            return obj

        raise NotFound("Object not found with id, uuid, controller_id, or tenant_name")
