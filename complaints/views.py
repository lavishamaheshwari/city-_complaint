from django.shortcuts import render, redirect
from .forms import ComplaintForm
from .models import Complaint
import json
import joblib
import os
from django.conf import settings

# Load ML model & vectorizer (if ML urgency prediction is needed)
ML_MODEL_PATH = os.path.join(settings.BASE_DIR, 'ml', 'urgency_model.pkl')
VECTORIZER_PATH = os.path.join(settings.BASE_DIR, 'ml', 'vectorizer.pkl')

if os.path.exists(ML_MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
    ml_model = joblib.load(ML_MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)
else:
    ml_model = None
    vectorizer = None


def home(request):
    return render(request, 'complaints/home.html')


def submit_complaint(request):
    if request.method == 'POST':
        form = ComplaintForm(request.POST, request.FILES)
        if form.is_valid():
            complaint = form.save(commit=False)

            # Save latitude and longitude from hidden fields
            lat = request.POST.get('latitude')
            lng = request.POST.get('longitude')
            if lat and lng:
                complaint.latitude = float(lat)
                complaint.longitude = float(lng)

            # ML-based urgency prediction (if model exists)
            if ml_model and vectorizer:
                X = vectorizer.transform([complaint.description])
                complaint.urgency = ml_model.predict(X)[0]

            # Default status
            complaint.status = 'In Progress'

            complaint.save()
            return redirect('dashboard')
    else:
        form = ComplaintForm()
    return render(request, 'complaints/submit_complaint.html', {'form': form})


def dashboard(request):
    complaints = Complaint.objects.all()

    # Prepare data for Leaflet map
    map_data = []
    for c in complaints:
        if c.latitude is not None and c.longitude is not None:
            map_data.append({
                'id': c.id,  # optional, useful for JS interaction
                'name': c.name,
                'description': c.description,
                'lat': c.latitude,
                'lng': c.longitude,
                'urgency': c.urgency,
                'status': c.status,
                'photo_url': c.photo.url if c.photo else ''
            })

    context = {
        'complaints': complaints,
        'map_data': json.dumps(map_data)
    }
    return render(request, 'complaints/dashboard.html', context)

def admin_dashboard(request):
    # Filter complaints based on status if filter is applied
    status_filter = request.GET.get('status')
    if status_filter in ['In Progress', 'Done']:
        complaints = Complaint.objects.filter(status=status_filter)
    else:
        complaints = Complaint.objects.all()
    
    # Handle marking complaint as Done
    if request.method == 'POST':
        complaint_id = request.POST.get('complaint_id')
        action = request.POST.get('action')
        if complaint_id and action == 'mark_done':
            complaint = Complaint.objects.get(id=complaint_id)
            complaint.status = 'Done'
            complaint.save()
            return redirect('admin_dashboard')
    
    context = {
        'complaints': complaints,
        'status_filter': status_filter
    }
    return render(request, 'complaints/admin_dashboard.html', context)
    complaints = Complaint.objects.all()  # Admin sees all complaints

    if request.method == 'POST':
        complaint_id = request.POST.get('complaint_id')
        action = request.POST.get('action')
        if complaint_id and action == 'mark_done':
            complaint = Complaint.objects.get(id=complaint_id)
            complaint.status = 'Done'
            complaint.save()
            return redirect('admin_dashboard')

    context = {
        'complaints': complaints
    }
    return render(request, 'complaints/admin_dashboard.html', context)