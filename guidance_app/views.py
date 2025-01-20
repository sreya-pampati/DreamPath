from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .forms import SkillForm
#from .models import Skill
from .models import UserSubmission, UserReport
from .forms import CustomUserCreationForm
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
import pickle
from django.contrib.auth.models import User
from django.contrib import messages
import pandas as pd
from sklearn.preprocessing import StandardScaler
import json
from django.shortcuts import render, redirect
from .forms import UserSubmission
from .forms import UserSubmissionForm

def form(request):
    if request.method == 'POST':
        form = UserSubmissionForm(request.POST)
        if form.is_valid():
            # Save the form data to the UserSubmission model
            user_submission = form.save()
            
            # Redirect to the results page
            return redirect('results')
    else:
        form = UserSubmissionForm()
    
    return render(request, 'form.html', {'form': form})

from django.shortcuts import render
import pickle
import numpy as np

from django.http import HttpResponse
import os

def result(request):
    model_path = 'guidance_app/data/model.pkl'
    scaler_path = 'guidance_app/data/scaler.pkl'  # Update this to the actual path of your model
    
    with open(model_path, "rb") as model_file:
        loaded_model = pickle.load(model_file)

    with open(scaler_path, "rb") as scaler_file:
        scaler = pickle.load(scaler_file)
    
    # Process POST data
    skills = {
        'DatabaseFundamentals': int(request.POST.get('Database Fundamentals', 0)),
        'ComputerArchitecture': int(request.POST.get('Computer Architecture', 0)),
        'DistributedComputingSystems': int(request.POST.get('Distributed Computing Systems', 0)),
        'CyberSecurity': int(request.POST.get('Cyber Security', 0)),
        'Networking': int(request.POST.get('Networking', 0)),
        'Development': int(request.POST.get('Development', 0)),
        'ProgrammingSkills': int(request.POST.get('Programming Skills', 0)),
        'ProjectManagement': int(request.POST.get('Project Management', 0)),
        'ComputerForensicsFundamentals': int(request.POST.get('Computer Forensics Fundamentals', 0)),
        'TechnicalCommunication': int(request.POST.get('Technical Communication', 0)),
        'AImachineLearning': int(request.POST.get('AI ML', 0)),
        'SoftwareEngineering': int(request.POST.get('Software Engineering', 0)),
        'BusinessAnalysis': int(request.POST.get('Business Analysis', 0)),
        'CommunicationSkills': int(request.POST.get('Communication skills', 0)),
        'DataScience': int(request.POST.get('Data Science', 0)),
        'TroubleshootingSkills': int(request.POST.get('Troubleshooting skills', 0)),
        'GraphicsDesigning': int(request.POST.get('Graphics Designing', 0)),
    }

    # Prepare the data for prediction
    features = [list(skills.values())]
    features_scaled = scaler.transform(features)

    # Make prediction
    probabilities = loaded_model.predict_proba(features_scaled)
    top_3_indices = np.argsort(probabilities[0])[-3:][::-1]
    top_3_roles = [loaded_model.classes_[i] for i in top_3_indices]

    # Find the strongest skill
    strongest_skill = max(skills, key=skills.get)

    # Save the report to the UserReport model
    if request.user.is_authenticated:  # Ensure the user is logged in
        user_report = UserReport.objects.create(
            user=request.user,
            first_name=request.user.first_name,
            last_name=request.user.last_name,
            recommended_jobs=json.dumps(top_3_roles),  # Storing recommended jobs as JSON
            strongest_skill=strongest_skill
        )
        user_report.save()

    return render(request, 'results.html', {
        'skills': skills,
        'suggested_role': top_3_roles,
        'strongest_skill': strongest_skill
    })

def index(request):
    return render(request, "index.html")

def home_view(request):
    return render(request, 'home.html')

def results_view(request):
    return render(request, 'results.html')

def courses_view(request):
    return render(request, 'courses.html')

def test_view(request):
    return render(request, 'test.html')

def contact_view(request):
    return render(request, 'contact.html')

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                print("User logged in", user.first_name)

                return redirect('home')  # Redirect to the home page after login
            else:
                form.add_error(None, 'Invalid username or password')
    else:
        form = AuthenticationForm()
    
    return render(request, 'login.html', {'form': form})

def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful.")
            return redirect('login')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = CustomUserCreationForm()

    return render(request, 'signup.html', {'form': form})

def job_roles_page(request):
    return render(request, 'job_roles.html')  # Assuming you have a template called job_roles.html

def database_administrator(request):
    return render(request, 'database_administrator.html')  # This assumes you have a template named 'databaseadministrator.html'

def hardware_engineer(request):
    return render(request, 'hardware_engineer.html')

def application_support_engineer(request):
    return render(request, 'application_support_engineer.html')

def cyber_security_specialist(request):
    return render(request, 'cyber_security_specialist.html')

def networking_engineer(request):
    return render(request, 'networking_engineer.html')

def software_developer(request):
    return render(request, 'software_developer.html')

def api_specialist(request):
    return render(request, 'api_specialist.html')

def project_manager(request):
    return render(request, 'project_manager.html')

def information_security(request):
    return render(request, 'information_security.html')

def technical_writer(request):
    return render(request, 'technical_writer.html')

def ai_ml_specialist(request):
    return render(request, 'ai_ml_specialist.html')

def software_tester_view(request):
    return render(request, 'software_tester.html')

def business_analyst(request):
    return render(request, 'business_analyst.html')

def customer_service_executive(request):
    return render(request, 'customer_service_executive.html')

def data_scientist_view(request):
    return render(request, 'data_scientist.html')

def helpdesk_engineer(request):
    return render(request, 'helpdesk_engineer.html')

def graphics_designer(request):
    return render(request, 'graphics_designer.html')

def test_view(request):
    return render(request, 'test.html')




