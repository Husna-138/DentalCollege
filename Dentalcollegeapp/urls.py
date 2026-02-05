from django.urls import path
from .import views


urlpatterns=[
    path('',views.home,name='home'),
    path('loginpage1',views.loginpage1,name='loginpage1'),
    path('aboutus',views.aboutus,name='aboutus'),
    path('news',views.news,name='news'),
    path('blogs',views.blogs,name='blogs'),
    path('testimonials',views.testimonials,name='testimonials'),
    path('career',views.career,name='career'),


    # Dashboards-Admin dashboard

    path('admindashboard',views.admindashboard,name='admindashboard'),
    path('view_records',views.view_records,name='view_records'),
    path('student_record',views.student_record,name='student_record'),
    path('ragging_report',views.ragging_report,name='ragging_report'),
    path('hodproffessor_record',views.hodproffessor_record,name='hodproffessor_record'),
    path('college_record',views.college_record,name='college_record'),
    path('course',views.course,name='course'),
    path('exam_details',views.exam_details,name='exam_details'),
    path('performer',views.performer,name='performer'),
    path('certification',views.certification,name='certification'),
    path('experience_certificate',views.experience_certificate,name='experience_certificate'),
    path('blacklist',views.blacklist,name='blacklist'),
    path('student_update',views.student_update,name='student_update'),
    path('notice_board',views.notice_board,name='notice_board'),
    path('lab_equipment',views.lab_equipment,name='lab_equipment'),
    path('wastemanagement_report',views.wastemanagement_report,name='wastemanagement_report'),
    path('events',views.events,name='events'),
    path('staff_dutyallocation',views.staff_dutyallocation,name='staff_dutyallocation'),
    path('staff_leaveapproval',views.staff_leaveapproval,name='staff_leaveapproval'),
    path('fees_fine',views.fees_fine,name='fees_fine'),
    path('staff_salaryhistory',views.staff_salaryhistory,name='staff_salaryhistory'),
    path('event_approval',views.event_approval,name='event_approval'),
    path('hiring_staff',views.hiring_staff,name='hiring_staff'),
    path('staffandstudents_instructions',views.staffandstudents_instructions,name='staffandstudents_instructions'),
    path('promote',views.promote,name='promote'),



    # hod Dashboard

    path('hoddashboard',views.hoddashboard,name='hoddashboard'),
    path('hod_viewattendence',views.hod_viewattendence,name='hod_viewattendence'),
    path('hod_academicuploads',views.hod_academicuploads,name='hod_academicuploads'),
    path('hod_studentrecords',views.hod_studentrecords,name='hod_studentrecords'),
    path('hod_professorrecord',views.hod_professorrecord,name='hod_professorrecord'),
    path('hod_notification',views.hod_notification,name='hod_notification'),
    path('hod_uploaddetails',views.hod_uploaddetails,name='hod_uploaddetails'),
    path('hod_repair',views.hod_repair,name='hod_repair'),
    path('hod_viewdesignation',views.hod_viewdesignation,name='hod_viewdesignation'),
    path('hod_blacklist',views.hod_blacklist,name='hod_blacklist'),
    path('hod_professorleave',views.hod_professorleave,name='hod_professorleave'),
    path('hod_assignclass',views.hod_assignclass,name='hod_assignclass'),
    path('hod_fine',views.hod_fine,name='hod_fine'),



    # Professor dashboard
    path('professordashboard',views.professordashboard,name='professordashboard'),
    path('professor_addstudents',views.professor_addstudents,name='professor_addstudents'),
    path('professor_uploaddocument',views.professor_uploaddocument,name='professor_uploaddocument'),
    path('professor_uploadmarks',views.professor_uploadmarks,name='professor_uploadmarks'),
    path('professor_repair',views.professor_repair,name='professor_repair'),
    path('professor_blackliststudent',views.professor_blackliststudent,name='professor_blackliststudent'),
    path('professor_studentleave',views.professor_studentleave,name='professor_studentleave'),
    path('professor_fine',views.professor_fine,name='professor_fine'),





    # Student dashboard

     path('studentdashboard',views.studentdashboard,name='studentdashboard'),
     path('student_viewdocument',views.student_viewdocument,name='student_viewdocument'),
     path('student_uploaddocuments',views.student_uploaddocuments,name='student_uploaddocuments'),
     path('student_uploadassignment',views.student_uploadassignment,name='student_uploadassignment'),
     path('student_repair',views.student_repair,name='student_repair'),
     path('student_feesstructure',views.student_feesstructure,name='student_feesstructure'),
     path('student_paymentreceipt',views.student_paymentreceipt,name='student_paymentreceipt'),
     path('student_leaverequest',views.student_leaverequest,name='student_leaverequest'),
     path('student_raggingcomplaint',views.student_raggingcomplaint,name='student_raggingcomplaint'),
     path('student_performance',views.student_performance,name='student_performance'),
     path('student_doubtclearance',views.student_doubtclearance,name='student_doubtclearance'),
     path('student_library',views.student_library,name='student_library'),






    # Staff Dashboard

    path('staffdashboard',views.staffdashboard,name='staffdashboard'),
    path('staff_allocatedduties',views.staff_allocatedduties,name='staff_allocatedduties'),
    path('staff_repair',views.staff_repair,name='staff_repair'),
    path('staff_leaverequest',views.staff_leaverequest,name='staff_leaverequest'),





    # Admission dashboard

    path('admissiondashboard',views.admissiondashboard,name='admissiondashboard'),
    path('admission_newstudent',views.admission_newstudent,name='admission_newstudent'),
    path('admission_necessaryid',views.admission_necessaryid,name='admission_necessaryid'),
    path('admission_uniformid',views.admission_uniformid,name='admission_uniformid'),
    path('admission_tc',views.admission_tc,name='admission_tc'),



    # Parents dashboard

    path('parentsdashboard',views.parentsdashboard,name='parentsdashboard'),
    path('parents_academicrecords',views.parents_academicrecords,name='parents_academicrecords'),
    path('parents_feesandpayment',views.parents_feesandpayment,name='parents_feesandpayment'),
    path('parents_doubtdesk',views.parents_doubtdesk,name='parents_doubtdesk')
]