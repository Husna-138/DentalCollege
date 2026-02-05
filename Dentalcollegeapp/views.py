from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')



def loginpage1(request):
    return render(request,'loginpage1.html')



def aboutus(request):
    return render(request,'aboutus.html')


def news(request):
    return render(request,'news.html')


def blogs(request):
    return render(request,'blogs.html')


def testimonials(request):
    return render(request,'testimonials.html')


def career(request):
    return render(request,'career.html')



# Dashboards -Admin dashboard

def admindashboard(request):
    return render(request,'admindashboard.html')


def view_records(request):
    return render(request,'view_records.html')


def student_record(request):
    return render(request,'student_record.html')


def ragging_report(request):
    return render(request,'ragging_report.html')


def hodproffessor_record(request):
    return render(request,'hodproffessor_record.html')


def college_record(request):
    return render(request,'college_record.html')


def promote(request):
    return render(request,'promote.html')


def course(request):
    return render(request,'course.html')


def exam_details(request):
    return render(request,'exam_details.html')


def performer(request):
    return render(request,'performer.html')


def certification(request):
    return render(request,'certification.html')


def experience_certificate(request):
    return render(request,'experience_certificate.html')


def blacklist(request):
    return render(request,'blacklist.html')


def student_update(request):
    return render(request,'student_update.html')


def notice_board(request):
    return render(request,'notice_board.html')


def lab_equipment(request):
    return render(request,'lab_equipment.html')


def wastemanagement_report(request):
    return render(request,'wastemanagement_report.html')


def events(request):
    return render(request,'events.html')


def staff_dutyallocation(request):
    return render(request,'staff_dutyallocation.html')


def staff_leaveapproval(request):
    return render(request,'staff_leaveapproval.html')


def fees_fine(request):
    return render(request,'fees_fine.html')


def staff_salaryhistory(request):
    return render(request,'staff_salaryhistory.html')


def event_approval(request):
    return render(request,'event_approval.html')


def hiring_staff(request):
    return render(request,'hiring_staff.html')


def staffandstudents_instructions(request):
    return render(request,'staffandstudents_instructions.html')



# Hod Dashboard

def hoddashboard(request):
    return render(request,'hoddashboard.html')


def hod_viewattendence(request):
    return render(request,'hod_viewattendence.html')

def hod_academicuploads(request):
    return render(request,'hod_academicuploads.html')


def hod_studentrecords(request):
    return render(request,'hod_studentrecords.html')


def hod_professorrecord(request):
    return render(request,'hod_professorrecord.html')


def hod_notification(request):
    return render(request,'hod_notification.html')


def hod_uploaddetails(request):
    return render(request,'hod_uploaddetails.html')


def hod_repair(request):
    return render(request,'hod_repair.html')


def hod_viewdesignation(request):
    return render(request,'hod_viewdesignation.html')


def hod_blacklist(request):
    return render(request,'hod_blacklist.html')


def hod_professorleave(request):
    return render(request,'hod_professorleave.html')


def hod_assignclass(request):
    return render(request,'hod_assignclass.html')


def hod_fine(request):
    return render(request,'hod_fine.html')



# Professor Dashboard



def professordashboard(request):
    return render(request,'professordashboard.html')


def professor_addstudents(request):
    return render(request,'professor_addstudents.html')


def professor_uploaddocument(request):
    return render(request,'professor_uploaddocument.html')


def professor_uploadmarks(request):
    return render(request,'professor_uploadmarks.html')


def professor_repair(request):
    return render(request,'professor_repair.html')

def professor_blackliststudent(request):
    return render(request,'professor_blackliststudent.html')


def professor_studentleave(request):
    return render(request,'professor_studentleave.html')

def professor_fine(request):
    return render(request,'professor_fine.html')




# Student Dashboard

def studentdashboard(request):
    return render(request,'studentdashboard.html')


def student_viewdocument(request):
    return render(request,'student_viewdocument.html')


def student_uploaddocuments(request):
    return render(request,'student_uploaddocuments.html')


def student_uploadassignment(request):
    return render(request,'student_uploadassignment.html')


def student_repair(request):
    return render(request,'student_repair.html')


def student_feesstructure(request):
    return render(request,'student_feesstructure.html')


def student_paymentreceipt(request):
    return render(request,'student_paymentreceipt.html')


def student_leaverequest(request):
    return render(request,'student_leaverequest.html')


def student_raggingcomplaint(request):
    return render(request,'student_raggingcomplaint.html')


def student_performance(request):
    return render(request,'student_performance.html')


def student_doubtclearance(request):
    return render(request,'student_doubtclearance.html')


def student_library(request):
    return render(request,'student_library.html')






# Staff Dashboard

def staffdashboard(request):
    return render(request,'staffdashboard.html')


def staff_allocatedduties(request):
    return render(request,'staff_allocatedduties.html')


def staff_repair(request):
    return render(request,'staff_repair.html')


def staff_leaverequest(request):
    return render(request,'staff_leaverequest.html')




# admission dashboard

def admissiondashboard(request):
    return render(request,'admissiondashboard.html')


def admission_newstudent(request):
    return render(request,'admission_newstudent.html')


def admission_necessaryid(request):
    return render(request,'admission_necessaryid.html')


def admission_uniformid(request):
    return render(request,'admission_uniformid.html')


def admission_tc(request):
    return render(request,'admission_tc.html')



# parents dashboard

def parentsdashboard(request):
    return render(request,'parentsdashboard.html')


def parents_academicrecords(request):
    return render(request,'parents_academicrecords.html')


def parents_feesandpayment(request):
    return render(request,'parents_feesandpayment.html')



def parents_doubtdesk(request):
    return render(request,'parents_doubtdesk.html')