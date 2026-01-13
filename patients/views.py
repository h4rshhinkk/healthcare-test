from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import PatientRecord , AccessLog
from .serializers import PatientIntakeSerializer
from .utils import encrypt_value

from rest_framework.permissions import IsAuthenticated
from .utils import decrypt_value, mask_ssn

# Create your views here.

class PatientIntakeView(APIView):

    def post(self, request):
        serializer = PatientIntakeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = request.data

        ssn = None
        passport = None

        for ident in data.get("identifier", []):
            system = ident.get("system", "").lower()
            value = ident.get("value")

            if "us-ssn" in system:
                ssn = value

            elif "passport" in system:
                passport = value

        patient = PatientRecord.objects.create(
            patient_id=data["id"],
            full_name=" ".join(data["name"][0]["given"]) + " " + data["name"][0]["family"],
            gender=data["gender"],
            birth_date=data["birthDate"],
            ssn_encrypted=encrypt_value(ssn) if ssn else None,
            passport_encrypted=encrypt_value(passport) if passport else None,
            raw_payload=data
        )

        return Response(
            {"message": "Patient ingested successfully"},status=status.HTTP_201_CREATED
        )


class PatientDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, patient_id):
        patient = PatientRecord.objects.get(patient_id=patient_id)

        ssn = None
        if patient.ssn_encrypted:
            ssn = mask_ssn(decrypt_value(patient.ssn_encrypted))

        AccessLog.objects.create(
            patient=patient,
            accessed_by=request.user.username, 
            ip_address=request.META.get("REMOTE_ADDR")
        )

        return Response({
            "patient_id": patient.patient_id,
            "name": patient.full_name,
            "gender": patient.gender,
            "birth_date": patient.birth_date,
            "ssn": ssn
        })