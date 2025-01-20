from django.db import models

class Skill(models.Model):
    DatabaseFundamentals = models.IntegerField()
    ComputerArchitecture = models.IntegerField()
    DistributedComputingSystems = models.IntegerField()
    CyberSecurity = models.IntegerField()
    Networking = models.IntegerField()
    Development = models.IntegerField()
    ProgrammingSkills = models.IntegerField()
    ProjectManagement = models.IntegerField()
    ComputerForensicsFundamentals = models.IntegerField()
    TechnicalCommunication = models.IntegerField()
    AImachineLearning = models.IntegerField()
    SoftwareEngineering = models.IntegerField()
    BusinessAnalysis = models.IntegerField()
    CommunicationSkills = models.IntegerField()
    DataScience = models.IntegerField()
    TroubleshootingSkills = models.IntegerField()
    GraphicsDesigning = models.IntegerField()

class UserSubmission(models.Model):
    Database_Fundamentals = models.IntegerField()
    Computer_Architecture = models.IntegerField()
    Distributed_Computing_Systems = models.IntegerField()
    Cyber_Security = models.IntegerField()
    Networking = models.IntegerField()
    Development = models.IntegerField()
    Programming_Skills = models.IntegerField()
    Project_Management = models.IntegerField()
    Computer_Forensics_Fundamentals = models.IntegerField()
    Technical_Communication = models.IntegerField()
    AI_ML = models.IntegerField()
    Software_Engineering = models.IntegerField()
    Business_Analysis = models.IntegerField()
    Communication_skills = models.IntegerField()
    Data_Science = models.IntegerField()
    Troubleshooting_skills = models.IntegerField()
    Graphics_Designing = models.IntegerField()

from django.contrib.auth.models import User

class UserReport(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # Link to the User model
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    recommended_jobs = models.TextField()  # Store the recommended jobs, possibly as a JSON string
    strongest_skill = models.CharField(max_length=50)  # Optional: Strongest skill identified
    report_date = models.DateTimeField(auto_now_add=True)  # Automatically set the date of report creation

    def __str__(self):
        return f"Report for {self.user.username} on {self.report_date}"
