from django.contrib import admin
from django.urls import path
from guidance_app import views
from django.contrib.auth.views import LogoutView


urlpatterns = [
    path('', views.index, name='index'),
    path('admin/', admin.site.urls),
    path('home/', views.home_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('contact/', views.contact_view, name='contact'),
    path('courses/', views.courses_view, name='courses'),
    path('test/', views.test_view, name='test'),
    path('form/', views.form, name='form'),
    path('results/', views.result, name='results'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('job-roles/', views.job_roles_page, name='job_roles_page'),
    path('database-administrator/', views.database_administrator, name='database_administrator'),
    path('hardware-engineer/', views.hardware_engineer, name='hardware_engineer'),
    path('application-support-engineer/', views.application_support_engineer, name='application_support_engineer'),
    path('cyber-security-specialist/', views.cyber_security_specialist, name='cyber_security_specialist'),
    path('networking-engineer/', views.networking_engineer, name='networking_engineer'),
    path('software-developer/', views.software_developer, name='software_developer'),
    path('api-specialist/', views.api_specialist, name='api_specialist'),
    path('project_manager/', views.project_manager, name='project_manager'),
    path('information_security/', views.information_security, name='information_security'),
    path('technical_writer/', views.technical_writer, name='technical_writer'),
    path('ai_ml_specialist/', views.ai_ml_specialist, name='ai_ml_specialist'),
    path('software-tester/', views.software_tester_view, name='software_tester'),
    path('business-analyst/', views.business_analyst, name='business_analyst'),
    path('customer-service-executive/', views.customer_service_executive, name='customer_service_executive'),
    path('data-scientist/', views.data_scientist_view, name='data_scientist'),
    path('helpdesk-engineer/', views.helpdesk_engineer, name='helpdesk_engineer'),
    path('graphics-designer/', views.graphics_designer, name='graphics_designer'),
    path('test/', views.test_view, name='test'),

]
