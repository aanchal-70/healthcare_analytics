"""Rebuild the standalone dashboard and the Power BI encounter-level analysis export."""
import csv,json,sqlite3
from pathlib import Path
root=Path(__file__).resolve().parent
with sqlite3.connect(root/'healthcare.sqlite') as c:
    enc=c.execute("""SELECT EncounterID,PatientID,DepartmentID,AdmissionDate,DischargeDate,AdmissionType,PrimaryDiagnosis,DischargeOutcome,PayerType,BilledAmountINR,InsurerShareINR,PatientResponsibilityINR,AgeAtStartOf2025,AgeGroup,Gender,HomeCity,LengthOfStayDays,ReadmissionEligible,Readmitted30Days FROM v_encounters ORDER BY AdmissionDate,EncounterID""").fetchall()
    beds=c.execute("SELECT CensusDate,DepartmentID,StaffedBeds,OccupiedBeds FROM BedCensus ORDER BY CensusDate,DepartmentID").fetchall()
    depts=c.execute("SELECT DepartmentID,DepartmentName FROM Departments ORDER BY DepartmentID").fetchall()
    payload=json.dumps(dict(encounters=enc,beds=beds,departments=depts),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    template=(root/'src/dashboard.template.html').read_text(encoding='utf-8')
    (root/'index.html').write_text(template.replace('__DASHBOARD_DATA__',payload),encoding='utf-8')
    cur=c.execute("SELECT EncounterID,PatientID,DepartmentID,AdmissionDate,DischargeDate,AdmissionType,PrimaryDiagnosis,DischargeOutcome,PayerType,BilledAmountINR,InsurerShareINR,PatientResponsibilityINR,LengthOfStayDays,ReadmissionEligible,Readmitted30Days FROM v_encounters ORDER BY AdmissionDate,EncounterID")
    with (root/'powerbi/Encounters_Analyzed.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f);w.writerow([col[0] for col in cur.description]);w.writerows(cur)
print('Dashboard rebuilt.')
