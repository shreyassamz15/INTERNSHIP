import os
import re

GOVT_PORTALS = {
    "KEA_PORTAL": "https://cetonline.karnataka.gov.in/kea/",
    "JOSAA_PORTAL": "https://josaa.nic.in/",
    "COMEDK_PORTAL": "https://www.comedk.org/member-institutions",
    "NIRF_PORTAL": "https://nirfindia.org/",
    "SSP_SCHOLARSHIP_PORTAL": "https://ssp.postmatric.karnataka.gov.in/"
}

BRANCH_MULTIPLIERS = {
    "CSE": 1.0,
    "AI_DS": 1.15,
    "IT": 1.25,
    "ECE": 1.45,
    "EEE": 1.85,
    "ME": 2.50,
    "CE": 3.20
}

BRANCH_NAMES = {
    "CSE": "Computer Science & Engineering (CSE)",
    "AI_DS": "Artificial Intelligence & Data Science (AI & DS)",
    "IT": "Information Technology (IT)",
    "ECE": "Electronics & Communication Engg (ECE)",
    "EEE": "Electrical & Electronics Engg (EEE)",
    "ME": "Mechanical Engineering (ME)",
    "CE": "Civil Engineering (CE)"
}

KARNATAKA_COLLEGES = [
    # E001 - E010
    {"id": "kar_rvce", "name": "RV College of Engineering (RVCE)", "short_name": "RVCE Bengaluru", "location": "Mysore Road, Bengaluru", "website_url": "https://rvce.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-68188100", "kcet_code": "E001", "comedk_code": "E095", "nirf_rank": 35, "tier": "Top Autonomous / Govt Aided", "kcet_fee_annual": 112000, "comedk_fee_annual": 264000, "mgmt_fee_annual": 650000, "hostel_fee_annual": 135000, "avg_placement_lpa": 16.5, "highest_placement_lpa": 62.0, "placement_rate_pct": 95.5, "kcet_cse_cutoff": 450, "comedk_cse_cutoff": 680, "cutoffs": {"General": 450, "2A": 1200, "2B": 1500, "3A": 850, "3B": 750, "SC": 5400, "ST": 8200, "Cat-1": 1800}},
    {"id": "kar_uvce", "name": "University Visvesvaraya College of Engineering (UVCE)", "short_name": "UVCE Bengaluru", "location": "KR Circle, Bengaluru", "website_url": "https://uvce.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-22961800", "kcet_code": "E002", "comedk_code": "N/A (Govt Univ)", "nirf_rank": 72, "tier": "Government Autonomous University (Estd 1917)", "kcet_fee_annual": 45000, "comedk_fee_annual": 45000, "mgmt_fee_annual": 45000, "hostel_fee_annual": 45000, "avg_placement_lpa": 11.5, "highest_placement_lpa": 58.0, "placement_rate_pct": 94.0, "kcet_cse_cutoff": 850, "comedk_cse_cutoff": 850, "cutoffs": {"General": 850, "2A": 1950, "2B": 2200, "3A": 1400, "3B": 1150, "SC": 7800, "ST": 11000, "Cat-1": 2900}},
    {"id": "kar_bmsce", "name": "BMS College of Engineering (BMSCE)", "short_name": "BMSCE Basavanagudi", "location": "Basavanagudi, Bengaluru", "website_url": "https://bmsce.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-26622130", "kcet_code": "E003", "comedk_code": "E027", "nirf_rank": 65, "tier": "Top Autonomous / Govt Aided", "kcet_fee_annual": 105000, "comedk_fee_annual": 240000, "mgmt_fee_annual": 550000, "hostel_fee_annual": 125000, "avg_placement_lpa": 13.8, "highest_placement_lpa": 50.0, "placement_rate_pct": 92.0, "kcet_cse_cutoff": 1200, "comedk_cse_cutoff": 1850, "cutoffs": {"General": 1200, "2A": 2800, "2B": 3200, "3A": 1900, "3B": 1600, "SC": 9500, "ST": 14000, "Cat-1": 3800}},
    {"id": "kar_drait", "name": "Dr. Ambedkar Institute of Technology (Dr. AIT)", "short_name": "Dr. AIT Mallathahalli", "location": "Mallathahalli, Bengaluru", "website_url": "https://drait.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-23211505", "kcet_code": "E004", "comedk_code": "E041", "nirf_rank": 140, "tier": "Govt Aided Autonomous Institute", "kcet_fee_annual": 98000, "comedk_fee_annual": 220000, "mgmt_fee_annual": 350000, "hostel_fee_annual": 85000, "avg_placement_lpa": 7.8, "highest_placement_lpa": 32.0, "placement_rate_pct": 87.0, "kcet_cse_cutoff": 6500, "comedk_cse_cutoff": 9200, "cutoffs": {"General": 6500, "2A": 12500, "2B": 14000, "3A": 9200, "3B": 8100, "SC": 32000, "ST": 41000, "Cat-1": 16500}},
    {"id": "kar_msrit", "name": "MS Ramaiah Institute of Technology (MSRIT)", "short_name": "MSRIT Mathikere", "location": "MSR Nagar, Bengaluru", "website_url": "https://msrit.edu", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-23600822", "kcet_code": "E005", "comedk_code": "E077", "nirf_rank": 78, "tier": "Top Autonomous / Govt Aided", "kcet_fee_annual": 108000, "comedk_fee_annual": 245000, "mgmt_fee_annual": 580000, "hostel_fee_annual": 130000, "avg_placement_lpa": 12.5, "highest_placement_lpa": 48.0, "placement_rate_pct": 91.0, "kcet_cse_cutoff": 1650, "comedk_cse_cutoff": 2300, "cutoffs": {"General": 1650, "2A": 3500, "2B": 3900, "3A": 2400, "3B": 2100, "SC": 11500, "ST": 16500, "Cat-1": 4500}},
    {"id": "kar_mvjce", "name": "MVJ College of Engineering (MVJCE)", "short_name": "MVJCE Whitefield", "location": "Channasandra, Whitefield, Bengaluru", "website_url": "https://mvjce.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-42571241", "kcet_code": "E006", "comedk_code": "E084", "nirf_rank": 165, "tier": "NAAC A Grade Autonomous Institute", "kcet_fee_annual": 105000, "comedk_fee_annual": 225000, "mgmt_fee_annual": 380000, "hostel_fee_annual": 95000, "avg_placement_lpa": 6.8, "highest_placement_lpa": 27.5, "placement_rate_pct": 85.0, "kcet_cse_cutoff": 11500, "comedk_cse_cutoff": 16000, "cutoffs": {"General": 11500, "2A": 21000, "2B": 23500, "3A": 16500, "3B": 14200, "SC": 55000, "ST": 68000, "Cat-1": 27000}},
    {"id": "kar_gec_hassan", "name": "Government Engineering College (GEC Hassan)", "short_name": "GEC Hassan", "location": "Dairy Circle, Katihalli, Hassan", "website_url": "http://gechassan.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08172-240444", "kcet_code": "E007", "comedk_code": "N/A (Govt)", "nirf_rank": 190, "tier": "Government Engineering College", "kcet_fee_annual": 35000, "comedk_fee_annual": 35000, "mgmt_fee_annual": 35000, "hostel_fee_annual": 40000, "avg_placement_lpa": 5.5, "highest_placement_lpa": 18.0, "placement_rate_pct": 82.0, "kcet_cse_cutoff": 15500, "comedk_cse_cutoff": 15500, "cutoffs": {"General": 15500, "2A": 28000, "2B": 31000, "3A": 21000, "3B": 19000, "SC": 65000, "ST": 78000, "Cat-1": 34000}},
    {"id": "kar_bit", "name": "Bangalore Institute of Technology (BIT)", "short_name": "BIT VV Puram", "location": "VV Puram, KR Road, Bengaluru", "website_url": "https://bit-bangalore.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-26615865", "kcet_code": "E008", "comedk_code": "E019", "nirf_rank": 130, "tier": "Top Govt Aided", "kcet_fee_annual": 102000, "comedk_fee_annual": 230000, "mgmt_fee_annual": 400000, "hostel_fee_annual": 105000, "avg_placement_lpa": 9.2, "highest_placement_lpa": 38.0, "placement_rate_pct": 88.0, "kcet_cse_cutoff": 3900, "comedk_cse_cutoff": 5200, "cutoffs": {"General": 3900, "2A": 8100, "2B": 8900, "3A": 6200, "3B": 5400, "SC": 24500, "ST": 32500, "Cat-1": 10800}},
    {"id": "kar_pesce", "name": "PES College of Engineering (PESCE)", "short_name": "PESCE Mandya", "location": "KV Shankaragowda Road, Mandya", "website_url": "https://pesce.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08232-220043", "kcet_code": "E009", "comedk_code": "E096", "nirf_rank": 148, "tier": "Govt Aided Autonomous Institute", "kcet_fee_annual": 95000, "comedk_fee_annual": 215000, "mgmt_fee_annual": 340000, "hostel_fee_annual": 75000, "avg_placement_lpa": 6.8, "highest_placement_lpa": 24.0, "placement_rate_pct": 85.5, "kcet_cse_cutoff": 9800, "comedk_cse_cutoff": 13500, "cutoffs": {"General": 9800, "2A": 18000, "2B": 20000, "3A": 13500, "3B": 11800, "SC": 46000, "ST": 56000, "Cat-1": 23500}},
    {"id": "kar_ssit", "name": "Sri Siddhartha Institute of Technology (SSIT)", "short_name": "SSIT Tumakuru", "location": "Maralur, Tumakuru", "website_url": "https://ssit.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0816-2200314", "kcet_code": "E010", "comedk_code": "E117", "nirf_rank": 170, "tier": "Deemed / VTU Affiliated Autonomous", "kcet_fee_annual": 102000, "comedk_fee_annual": 210000, "mgmt_fee_annual": 320000, "hostel_fee_annual": 80000, "avg_placement_lpa": 6.0, "highest_placement_lpa": 22.0, "placement_rate_pct": 83.0, "kcet_cse_cutoff": 13500, "comedk_cse_cutoff": 18500, "cutoffs": {"General": 13500, "2A": 24000, "2B": 27000, "3A": 18500, "3B": 16200, "SC": 58000, "ST": 70000, "Cat-1": 29000}},
    
    # E011 - E020
    {"id": "kar_sksjt", "name": "SKSJT Institute of Technology", "short_name": "SKSJT KR Circle", "location": "KR Circle, Bengaluru", "website_url": "http://sksjti.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-22260584", "kcet_code": "E011", "comedk_code": "N/A (Govt)", "nirf_rank": 185, "tier": "Government Engineering Institute", "kcet_fee_annual": 38000, "comedk_fee_annual": 38000, "mgmt_fee_annual": 38000, "hostel_fee_annual": 45000, "avg_placement_lpa": 5.8, "highest_placement_lpa": 19.0, "placement_rate_pct": 82.5, "kcet_cse_cutoff": 12000, "comedk_cse_cutoff": 12000, "cutoffs": {"General": 12000, "2A": 22000, "2B": 25000, "3A": 17000, "3B": 15000, "SC": 52000, "ST": 64000, "Cat-1": 28000}},
    {"id": "kar_sir_mvit", "name": "Sir M Visvesvaraya Institute of Technology (Sir MVIT)", "short_name": "Sir MVIT Yelahanka", "location": "Hunasamaranahalli, International Airport Road, Bengaluru", "website_url": "https://sirmvit.edu", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-28384201", "kcet_code": "E012", "comedk_code": "E114", "nirf_rank": 135, "tier": "Govt Aided / Autonomous Institute", "kcet_fee_annual": 102000, "comedk_fee_annual": 230000, "mgmt_fee_annual": 410000, "hostel_fee_annual": 105000, "avg_placement_lpa": 8.5, "highest_placement_lpa": 36.0, "placement_rate_pct": 88.0, "kcet_cse_cutoff": 5800, "comedk_cse_cutoff": 8200, "cutoffs": {"General": 5800, "2A": 11500, "2B": 13000, "3A": 8800, "3B": 7500, "SC": 34000, "ST": 43000, "Cat-1": 15000}},
    {"id": "kar_hkbk", "name": "HKBK College of Engineering", "short_name": "HKBK Nagawara", "location": "Nagawara, Manyata Tech Park Road, Bengaluru", "website_url": "https://hkbk.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-25441722", "kcet_code": "E013", "comedk_code": "E050", "nirf_rank": 195, "tier": "VTU Affiliated Engineering Institute", "kcet_fee_annual": 105000, "comedk_fee_annual": 220000, "mgmt_fee_annual": 320000, "hostel_fee_annual": 90000, "avg_placement_lpa": 5.6, "highest_placement_lpa": 22.0, "placement_rate_pct": 81.5, "kcet_cse_cutoff": 17500, "comedk_cse_cutoff": 23000, "cutoffs": {"General": 17500, "2A": 31000, "2B": 34000, "3A": 23500, "3B": 21000, "SC": 72000, "ST": 84000, "Cat-1": 36000}},
    {"id": "kar_dsce", "name": "Dayananda Sagar College of Engineering (DSCE)", "short_name": "DSCE Kumaraswamy Layout", "location": "Kumaraswamy Layout, Bengaluru", "website_url": "https://dayanandasagar.edu", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-42161750", "kcet_code": "E014", "comedk_code": "E040", "nirf_rank": 125, "tier": "Top Autonomous / Govt Aided", "kcet_fee_annual": 108000, "comedk_fee_annual": 240000, "mgmt_fee_annual": 450000, "hostel_fee_annual": 120000, "avg_placement_lpa": 10.5, "highest_placement_lpa": 45.0, "placement_rate_pct": 90.0, "kcet_cse_cutoff": 3400, "comedk_cse_cutoff": 4800, "cutoffs": {"General": 3400, "2A": 7200, "2B": 8100, "3A": 5400, "3B": 4800, "SC": 22000, "ST": 29000, "Cat-1": 9500}},
    {"id": "kar_svce", "name": "Sri Venkateswara College of Engineering (SVCE)", "short_name": "SVCE Yelahanka", "location": "Vidyanagar, Yelahanka, Bengaluru", "website_url": "https://svce.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-28372800", "kcet_code": "E015", "comedk_code": "E120", "nirf_rank": 180, "tier": "NAAC A Grade Autonomous Institute", "kcet_fee_annual": 105000, "comedk_fee_annual": 220000, "mgmt_fee_annual": 350000, "hostel_fee_annual": 90000, "avg_placement_lpa": 6.2, "highest_placement_lpa": 25.0, "placement_rate_pct": 84.0, "kcet_cse_cutoff": 12800, "comedk_cse_cutoff": 17500, "cutoffs": {"General": 12800, "2A": 23000, "2B": 25500, "3A": 17800, "3B": 15500, "SC": 60000, "ST": 72000, "Cat-1": 31000}},
    {"id": "kar_pesu", "name": "PES University (RR Campus)", "short_name": "PESU Banashankari", "location": "100 Feet Ring Road, Banashankari 3rd Stage, Bengaluru", "website_url": "https://pes.edu", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-26721983", "kcet_code": "E016", "comedk_code": "N/A (PESSAT)", "nirf_rank": 85, "tier": "Top Autonomous / State Private University", "kcet_fee_annual": 112000, "comedk_fee_annual": 380000, "mgmt_fee_annual": 450000, "hostel_fee_annual": 130000, "avg_placement_lpa": 13.5, "highest_placement_lpa": 52.0, "placement_rate_pct": 93.0, "kcet_cse_cutoff": 1100, "comedk_cse_cutoff": 1500, "cutoffs": {"General": 1100, "2A": 2500, "2B": 2900, "3A": 1700, "3B": 1450, "SC": 8800, "ST": 13000, "Cat-1": 3400}},
    {"id": "kar_reva", "name": "REVA University", "short_name": "REVA Yelahanka", "location": "Rukmini Knowledge Park, Yelahanka, Bengaluru", "website_url": "https://reva.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-46966966", "kcet_code": "E017", "comedk_code": "N/A (REVA CET)", "nirf_rank": 115, "tier": "State Private University with KEA Seats", "kcet_fee_annual": 110000, "comedk_fee_annual": 280000, "mgmt_fee_annual": 390000, "hostel_fee_annual": 120000, "avg_placement_lpa": 8.2, "highest_placement_lpa": 36.0, "placement_rate_pct": 87.5, "kcet_cse_cutoff": 7800, "comedk_cse_cutoff": 10500, "cutoffs": {"General": 7800, "2A": 15000, "2B": 17000, "3A": 11500, "3B": 9800, "SC": 39000, "ST": 48000, "Cat-1": 20000}},
    {"id": "kar_alliance", "name": "Alliance College of Engineering & Design", "short_name": "Alliance Anekal", "location": "Chandapura-Anekal Main Road, Bengaluru", "website_url": "https://alliance.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-46675600", "kcet_code": "E018", "comedk_code": "E004", "nirf_rank": 175, "tier": "Private University with KEA Quota", "kcet_fee_annual": 105000, "comedk_fee_annual": 240000, "mgmt_fee_annual": 350000, "hostel_fee_annual": 115000, "avg_placement_lpa": 6.5, "highest_placement_lpa": 24.0, "placement_rate_pct": 84.5, "kcet_cse_cutoff": 14000, "comedk_cse_cutoff": 19000, "cutoffs": {"General": 14000, "2A": 25000, "2B": 28000, "3A": 19000, "3B": 17000, "SC": 60000, "ST": 72000, "Cat-1": 30000}},
    {"id": "kar_cmrit", "name": "CMR Institute of Technology (CMRIT)", "short_name": "CMRIT ITPL", "location": "ITPL Main Road, Marathahalli, Bengaluru", "website_url": "https://cmrit.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-28524466", "kcet_code": "E019", "comedk_code": "E033", "nirf_rank": 155, "tier": "NAAC A+ Autonomous Institute", "kcet_fee_annual": 105000, "comedk_fee_annual": 230000, "mgmt_fee_annual": 380000, "hostel_fee_annual": 110000, "avg_placement_lpa": 7.6, "highest_placement_lpa": 30.0, "placement_rate_pct": 86.5, "kcet_cse_cutoff": 8200, "comedk_cse_cutoff": 11500, "cutoffs": {"General": 8200, "2A": 15800, "2B": 17500, "3A": 12200, "3B": 10500, "SC": 41000, "ST": 50000, "Cat-1": 21500}},
    {"id": "kar_nhce", "name": "New Horizon College of Engineering (NHCE)", "short_name": "NHCE Marathahalli", "location": "Outer Ring Road, Kadubesanahalli, Bengaluru", "website_url": "https://newhorizonindia.edu", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-66297777", "kcet_code": "E020", "comedk_code": "E088", "nirf_rank": 120, "tier": "NAAC A Grade Autonomous Institute", "kcet_fee_annual": 108000, "comedk_fee_annual": 240000, "mgmt_fee_annual": 420000, "hostel_fee_annual": 115000, "avg_placement_lpa": 9.0, "highest_placement_lpa": 40.0, "placement_rate_pct": 89.0, "kcet_cse_cutoff": 6200, "comedk_cse_cutoff": 8800, "cutoffs": {"General": 6200, "2A": 12000, "2B": 13800, "3A": 9400, "3B": 8000, "SC": 35000, "ST": 44000, "Cat-1": 15800}},
    
    # E021 - E030
    {"id": "kar_oxford", "name": "The Oxford College of Engineering", "short_name": "Oxford Bommanahalli", "location": "Hosur Road, Bommanahalli, Bengaluru", "website_url": "https://theoxford.edu", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-61754603", "kcet_code": "E021", "comedk_code": "E121", "nirf_rank": 185, "tier": "VTU Affiliated Autonomous", "kcet_fee_annual": 102000, "comedk_fee_annual": 220000, "mgmt_fee_annual": 320000, "hostel_fee_annual": 90000, "avg_placement_lpa": 5.8, "highest_placement_lpa": 22.0, "placement_rate_pct": 82.0, "kcet_cse_cutoff": 16000, "comedk_cse_cutoff": 21500, "cutoffs": {"General": 16000, "2A": 28000, "2B": 31000, "3A": 21500, "3B": 19000, "SC": 68000, "ST": 80000, "Cat-1": 34000}},
    {"id": "kar_brindavan", "name": "Brindavan College of Engineering", "short_name": "Brindavan Yelahanka", "location": "Dwarakanagar, Bagalur Main Road, Yelahanka, Bengaluru", "website_url": "https://brindavancollege.com", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-28478388", "kcet_code": "E022", "comedk_code": "E030", "nirf_rank": 215, "tier": "VTU Affiliated Engineering College", "kcet_fee_annual": 98000, "comedk_fee_annual": 205000, "mgmt_fee_annual": 280000, "hostel_fee_annual": 85000, "avg_placement_lpa": 5.1, "highest_placement_lpa": 18.0, "placement_rate_pct": 79.5, "kcet_cse_cutoff": 24000, "comedk_cse_cutoff": 31000, "cutoffs": {"General": 24000, "2A": 41000, "2B": 45000, "3A": 32000, "3B": 28000, "SC": 88000, "ST": 98000, "Cat-1": 48000}},
    {"id": "kar_sjbit", "name": "SJB Institute of Technology (SJBIT)", "short_name": "SJBIT Kengeri", "location": "BGS Health City, Kengeri, Bengaluru", "website_url": "https://sjbit.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-28612445", "kcet_code": "E023", "comedk_code": "E116", "nirf_rank": 145, "tier": "NAAC A Grade Autonomous", "kcet_fee_annual": 105000, "comedk_fee_annual": 225000, "mgmt_fee_annual": 380000, "hostel_fee_annual": 100000, "avg_placement_lpa": 7.5, "highest_placement_lpa": 32.0, "placement_rate_pct": 86.0, "kcet_cse_cutoff": 7200, "comedk_cse_cutoff": 9800, "cutoffs": {"General": 7200, "2A": 13800, "2B": 15500, "3A": 10800, "3B": 9200, "SC": 38000, "ST": 47000, "Cat-1": 18500}},
    {"id": "kar_jssate", "name": "JSS Academy of Technical Education (JSSATE)", "short_name": "JSSATE Uttarahalli", "location": "JSS Campus, Uttarahalli Road, Bengaluru", "website_url": "https://jssateb.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-28612565", "kcet_code": "E024", "comedk_code": "E059", "nirf_rank": 138, "tier": "NBA Accredited Autonomous", "kcet_fee_annual": 105000, "comedk_fee_annual": 230000, "mgmt_fee_annual": 400000, "hostel_fee_annual": 105000, "avg_placement_lpa": 8.0, "highest_placement_lpa": 35.0, "placement_rate_pct": 87.5, "kcet_cse_cutoff": 6800, "comedk_cse_cutoff": 9400, "cutoffs": {"General": 6800, "2A": 13200, "2B": 14800, "3A": 10200, "3B": 8800, "SC": 36000, "ST": 45000, "Cat-1": 17800}},
    {"id": "kar_rnsit", "name": "RNS Institute of Technology (RNSIT)", "short_name": "RNSIT Channasandra", "location": "RR Nagar Post, Channasandra, Bengaluru", "website_url": "https://rnsit.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-28611880", "kcet_code": "E025", "comedk_code": "E100", "nirf_rank": 132, "tier": "Top Autonomous Institute", "kcet_fee_annual": 105000, "comedk_fee_annual": 235000, "mgmt_fee_annual": 410000, "hostel_fee_annual": 110000, "avg_placement_lpa": 8.6, "highest_placement_lpa": 38.0, "placement_rate_pct": 88.5, "kcet_cse_cutoff": 5100, "comedk_cse_cutoff": 7400, "cutoffs": {"General": 5100, "2A": 10200, "2B": 11500, "3A": 7900, "3B": 6700, "SC": 31000, "ST": 40000, "Cat-1": 14000}},
    {"id": "kar_gat", "name": "Global Academy of Technology (GAT)", "short_name": "GAT RR Nagar", "location": "Rajarajeshwarinagar, Bengaluru", "website_url": "https://gat.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-28603158", "kcet_code": "E026", "comedk_code": "E046", "nirf_rank": 150, "tier": "NAAC A Grade Autonomous", "kcet_fee_annual": 105000, "comedk_fee_annual": 225000, "mgmt_fee_annual": 370000, "hostel_fee_annual": 95000, "avg_placement_lpa": 7.2, "highest_placement_lpa": 28.0, "placement_rate_pct": 85.5, "kcet_cse_cutoff": 8900, "comedk_cse_cutoff": 12200, "cutoffs": {"General": 8900, "2A": 16800, "2B": 18800, "3A": 13200, "3B": 11500, "SC": 43000, "ST": 53000, "Cat-1": 22500}},
    {"id": "kar_nmit", "name": "Nitte Meenakshi Institute of Technology (NMIT)", "short_name": "NMIT Yelahanka", "location": "Govindapura, Yelahanka, Bengaluru", "website_url": "https://nmit.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-22167800", "kcet_code": "E027", "comedk_code": "E087", "nirf_rank": 135, "tier": "NAAC A+ Grade Autonomous Institute", "kcet_fee_annual": 105000, "comedk_fee_annual": 235000, "mgmt_fee_annual": 410000, "hostel_fee_annual": 110000, "avg_placement_lpa": 8.4, "highest_placement_lpa": 41.0, "placement_rate_pct": 88.0, "kcet_cse_cutoff": 5500, "comedk_cse_cutoff": 7900, "cutoffs": {"General": 5500, "2A": 11000, "2B": 12500, "3A": 8400, "3B": 7200, "SC": 33000, "ST": 42000, "Cat-1": 14500}},
    {"id": "kar_dbit", "name": "Don Bosco Institute of Technology (DBIT)", "short_name": "DBIT Kumbalagodu", "location": "Mysore Road, Kumbalagodu, Bengaluru", "website_url": "https://dbit.co.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-28437028", "kcet_code": "E028", "comedk_code": "E043", "nirf_rank": 188, "tier": "VTU Affiliated Autonomous", "kcet_fee_annual": 102000, "comedk_fee_annual": 215000, "mgmt_fee_annual": 310000, "hostel_fee_annual": 88000, "avg_placement_lpa": 5.8, "highest_placement_lpa": 22.0, "placement_rate_pct": 82.5, "kcet_cse_cutoff": 15800, "comedk_cse_cutoff": 21000, "cutoffs": {"General": 15800, "2A": 27500, "2B": 30500, "3A": 21000, "3B": 18800, "SC": 66000, "ST": 79000, "Cat-1": 33500}},
    {"id": "kar_sdmcet", "name": "SDM College of Engineering & Technology (SDMCET)", "short_name": "SDMCET Dharwad", "location": "Dhavalagiri, Dharwad", "website_url": "https://sdmcet.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0836-2447465", "kcet_code": "E029", "comedk_code": "E107", "nirf_rank": 128, "tier": "Top North Karnataka Govt Aided Autonomous", "kcet_fee_annual": 98000, "comedk_fee_annual": 225000, "mgmt_fee_annual": 360000, "hostel_fee_annual": 82000, "avg_placement_lpa": 7.8, "highest_placement_lpa": 30.0, "placement_rate_pct": 87.0, "kcet_cse_cutoff": 6400, "comedk_cse_cutoff": 9100, "cutoffs": {"General": 6400, "2A": 12200, "2B": 13800, "3A": 9400, "3B": 8100, "SC": 33000, "ST": 42000, "Cat-1": 16200}},
    {"id": "kar_sit_tumkur", "name": "Siddaganga Institute of Technology (SIT)", "short_name": "SIT Tumakuru", "location": "BH Road, Tumakuru", "website_url": "http://www.sit.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0816-2214000", "kcet_code": "E030", "comedk_code": "E115", "nirf_rank": 100, "tier": "Top Govt Aided Autonomous", "kcet_fee_annual": 95000, "comedk_fee_annual": 225000, "mgmt_fee_annual": 380000, "hostel_fee_annual": 85000, "avg_placement_lpa": 8.8, "highest_placement_lpa": 36.5, "placement_rate_pct": 89.0, "kcet_cse_cutoff": 4800, "comedk_cse_cutoff": 6800, "cutoffs": {"General": 4800, "2A": 9800, "2B": 10800, "3A": 7400, "3B": 6200, "SC": 28000, "ST": 36000, "Cat-1": 12800}},
    
    # E031 - E040
    {"id": "kar_kle_hubli", "name": "KLE Technological University (BVB College of Engg)", "short_name": "KLE Tech / BVB Hubballi", "location": "Vidyanagar, Hubballi", "website_url": "https://kletech.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0836-2378101", "kcet_code": "E031", "comedk_code": "E034", "nirf_rank": 101, "tier": "Top North Karnataka Autonomous University", "kcet_fee_annual": 102000, "comedk_fee_annual": 230000, "mgmt_fee_annual": 390000, "hostel_fee_annual": 88000, "avg_placement_lpa": 8.5, "highest_placement_lpa": 43.0, "placement_rate_pct": 88.5, "kcet_cse_cutoff": 5200, "comedk_cse_cutoff": 7500, "cutoffs": {"General": 5200, "2A": 10500, "2B": 11800, "3A": 8100, "3B": 6900, "SC": 31000, "ST": 39000, "Cat-1": 14200}},
    {"id": "kar_vdit_haliyal", "name": "KLS Vishwanathrao Deshpande Institute of Technology", "short_name": "VDIT Haliyal", "location": "Udyog Vidyanagar, Haliyal, Uttara Kannada", "website_url": "https://klsvdit.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08284-220861", "kcet_code": "E032", "comedk_code": "E063", "nirf_rank": 195, "tier": "VTU Affiliated Engineering Institute", "kcet_fee_annual": 95000, "comedk_fee_annual": 205000, "mgmt_fee_annual": 290000, "hostel_fee_annual": 75000, "avg_placement_lpa": 5.4, "highest_placement_lpa": 18.0, "placement_rate_pct": 80.0, "kcet_cse_cutoff": 18500, "comedk_cse_cutoff": 24000, "cutoffs": {"General": 18500, "2A": 32000, "2B": 36000, "3A": 25000, "3B": 22000, "SC": 75000, "ST": 86000, "Cat-1": 38000}},
    {"id": "kar_bec_bagalkot", "name": "Basaveshwar Engineering College (BEC)", "short_name": "BEC Bagalkot", "location": "Vidyagiri, Bagalkot", "website_url": "https://becbgk.edu", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08354-237225", "kcet_code": "E033", "comedk_code": "E023", "nirf_rank": 152, "tier": "Govt Aided Autonomous Institute", "kcet_fee_annual": 85000, "comedk_fee_annual": 210000, "mgmt_fee_annual": 320000, "hostel_fee_annual": 72000, "avg_placement_lpa": 6.5, "highest_placement_lpa": 22.0, "placement_rate_pct": 84.0, "kcet_cse_cutoff": 10200, "comedk_cse_cutoff": 14500, "cutoffs": {"General": 10200, "2A": 19000, "2B": 21500, "3A": 14500, "3B": 12800, "SC": 48000, "ST": 58000, "Cat-1": 25000}},
    {"id": "kar_maratha_mandal", "name": "Maratha Mandal Engineering College", "short_name": "Maratha Mandal Belagavi", "location": "RS No 104, Halaga, Belagavi", "website_url": "https://mmec.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0831-2411192", "kcet_code": "E034", "comedk_code": "E080", "nirf_rank": 220, "tier": "VTU Affiliated Engineering Institute", "kcet_fee_annual": 92000, "comedk_fee_annual": 200000, "mgmt_fee_annual": 270000, "hostel_fee_annual": 70000, "avg_placement_lpa": 4.8, "highest_placement_lpa": 16.0, "placement_rate_pct": 78.0, "kcet_cse_cutoff": 26000, "comedk_cse_cutoff": 33000, "cutoffs": {"General": 26000, "2A": 44000, "2B": 48000, "3A": 35000, "3B": 31000, "SC": 92000, "ST": 105000, "Cat-1": 52000}},
    {"id": "kar_anjuman_bhatkal", "name": "Anjuman Engineering College", "short_name": "Anjuman Bhatkal", "location": "Anjumanabad, Bhatkal, Uttara Kannada", "website_url": "https://anjuman.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08385-226443", "kcet_code": "E035", "comedk_code": "E014", "nirf_rank": 210, "tier": "VTU Affiliated Engineering Institute", "kcet_fee_annual": 95000, "comedk_fee_annual": 200000, "mgmt_fee_annual": 280000, "hostel_fee_annual": 72000, "avg_placement_lpa": 5.0, "highest_placement_lpa": 17.0, "placement_rate_pct": 79.0, "kcet_cse_cutoff": 22000, "comedk_cse_cutoff": 29000, "cutoffs": {"General": 22000, "2A": 39000, "2B": 43000, "3A": 30000, "3B": 26000, "SC": 84000, "ST": 94000, "Cat-1": 44000}},
    {"id": "kar_bldea_bijapur", "name": "BLDEA's VP Dr PG Halakatti College of Engg", "short_name": "BLDEA Vijayapura", "location": "Ashram Road, Vijayapura", "website_url": "https://bldeacet.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08352-261120", "kcet_code": "E036", "comedk_code": "E025", "nirf_rank": 178, "tier": "North Karnataka Autonomous", "kcet_fee_annual": 95000, "comedk_fee_annual": 210000, "mgmt_fee_annual": 310000, "hostel_fee_annual": 75000, "avg_placement_lpa": 5.9, "highest_placement_lpa": 20.0, "placement_rate_pct": 82.0, "kcet_cse_cutoff": 14800, "comedk_cse_cutoff": 19800, "cutoffs": {"General": 14800, "2A": 26000, "2B": 29000, "3A": 20000, "3B": 17800, "SC": 62000, "ST": 74000, "Cat-1": 31500}},
    {"id": "kar_rymec_bellary", "name": "Rao Bahadur Y Mahabaleswarappa Engg College (RYMEC)", "short_name": "RYMEC Ballari", "location": "Cantonment, Ballari", "website_url": "https://rymec.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08392-244809", "kcet_code": "E037", "comedk_code": "E103", "nirf_rank": 182, "tier": "371J HK Quota Engineering College", "kcet_fee_annual": 95000, "comedk_fee_annual": 205000, "mgmt_fee_annual": 300000, "hostel_fee_annual": 70000, "avg_placement_lpa": 5.6, "highest_placement_lpa": 18.0, "placement_rate_pct": 81.0, "kcet_cse_cutoff": 16200, "comedk_cse_cutoff": 21800, "cutoffs": {"General": 16200, "2A": 28000, "2B": 31000, "3A": 22000, "3B": 19500, "SC": 65000, "ST": 77000, "Cat-1": 34000}},
    {"id": "kar_pdace_gulbarga", "name": "PDA College of Engineering (PDACE)", "short_name": "PDACE Kalaburagi", "location": "Aiwan-E-Shahi Area, Kalaburagi", "website_url": "https://pdaengg.com", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08472-220337", "kcet_code": "E038", "comedk_code": "E094", "nirf_rank": 165, "tier": "Top HK Region Govt Aided Autonomous", "kcet_fee_annual": 92000, "comedk_fee_annual": 205000, "mgmt_fee_annual": 310000, "hostel_fee_annual": 70000, "avg_placement_lpa": 6.0, "highest_placement_lpa": 21.0, "placement_rate_pct": 83.5, "kcet_cse_cutoff": 12500, "comedk_cse_cutoff": 17200, "cutoffs": {"General": 12500, "2A": 22500, "2B": 25000, "3A": 17500, "3B": 15200, "SC": 54000, "ST": 66000, "Cat-1": 28500}},
    {"id": "kar_git_belgaum", "name": "KLS Gogte Institute of Technology (GIT)", "short_name": "GIT Belagavi", "location": "Udyambag, Belagavi", "website_url": "https://git.edu", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0831-2405500", "kcet_code": "E039", "comedk_code": "E061", "nirf_rank": 160, "tier": "Top North Karnataka Autonomous", "kcet_fee_annual": 98000, "comedk_fee_annual": 220000, "mgmt_fee_annual": 350000, "hostel_fee_annual": 82000, "avg_placement_lpa": 7.2, "highest_placement_lpa": 26.0, "placement_rate_pct": 86.0, "kcet_cse_cutoff": 8800, "comedk_cse_cutoff": 12000, "cutoffs": {"General": 8800, "2A": 16500, "2B": 18500, "3A": 12800, "3B": 11200, "SC": 42000, "ST": 52000, "Cat-1": 22000}},
    {"id": "kar_gndec_bidar", "name": "Guru Nanak Dev Engineering College (GNDEC)", "short_name": "GNDEC Bidar", "location": "Mailoor Road, Bidar", "website_url": "https://gndecbidar.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08482-226949", "kcet_code": "E040", "comedk_code": "E048", "nirf_rank": 205, "tier": "371J HK Region Engineering Institute", "kcet_fee_annual": 95000, "comedk_fee_annual": 200000, "mgmt_fee_annual": 280000, "hostel_fee_annual": 70000, "avg_placement_lpa": 5.2, "highest_placement_lpa": 18.0, "placement_rate_pct": 80.0, "kcet_cse_cutoff": 19500, "comedk_cse_cutoff": 26000, "cutoffs": {"General": 19500, "2A": 34000, "2B": 38000, "3A": 27000, "3B": 24000, "SC": 78000, "ST": 89000, "Cat-1": 41000}},

    # E041 - E050
    {"id": "kar_nitk", "name": "National Institute of Technology Karnataka (NITK Surathkal)", "short_name": "NITK Surathkal", "location": "Surathkal, Mangaluru", "website_url": "https://nitk.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0824-2474000", "kcet_code": "E041", "comedk_code": "N/A (JEE Main)", "nirf_rank": 12, "tier": "Institute of National Importance", "kcet_fee_annual": 165000, "comedk_fee_annual": 165000, "mgmt_fee_annual": 165000, "hostel_fee_annual": 68000, "avg_placement_lpa": 16.8, "highest_placement_lpa": 72.0, "placement_rate_pct": 94.0, "kcet_cse_cutoff": 250, "comedk_cse_cutoff": 250, "cutoffs": {"General": 250, "2A": 650, "2B": 750, "3A": 450, "3B": 380, "SC": 2800, "ST": 4200, "Cat-1": 950}},
    {"id": "kar_sjec_mangalore", "name": "St Joseph Engineering College (SJEC)", "short_name": "SJEC Mangaluru", "location": "Vamanjoor, Mangaluru", "website_url": "https://sjec.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0824-2263753", "kcet_code": "E042", "comedk_code": "E118", "nirf_rank": 162, "tier": "NAAC A+ Grade Autonomous", "kcet_fee_annual": 105000, "comedk_fee_annual": 220000, "mgmt_fee_annual": 340000, "hostel_fee_annual": 88000, "avg_placement_lpa": 6.8, "highest_placement_lpa": 26.0, "placement_rate_pct": 85.0, "kcet_cse_cutoff": 10800, "comedk_cse_cutoff": 15200, "cutoffs": {"General": 10800, "2A": 19800, "2B": 22200, "3A": 15200, "3B": 13400, "SC": 51000, "ST": 62000, "Cat-1": 26000}},
    {"id": "kar_nmamit_nitte", "name": "NMAM Institute of Technology (NMAMIT)", "short_name": "NMAMIT Nitte", "location": "Nitte, Karkala Tq, Udupi", "website_url": "https://nmamit.nitte.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08258-281263", "kcet_code": "E043", "comedk_code": "E090", "nirf_rank": 138, "tier": "Nitte Deemed University Autonomous", "kcet_fee_annual": 105000, "comedk_fee_annual": 235000, "mgmt_fee_annual": 380000, "hostel_fee_annual": 90000, "avg_placement_lpa": 7.9, "highest_placement_lpa": 32.0, "placement_rate_pct": 87.5, "kcet_cse_cutoff": 6900, "comedk_cse_cutoff": 9600, "cutoffs": {"General": 6900, "2A": 13500, "2B": 15000, "3A": 10500, "3B": 9000, "SC": 37000, "ST": 46000, "Cat-1": 18000}},
    {"id": "kar_sahyadri_mangalore", "name": "Sahyadri College of Engineering & Management", "short_name": "Sahyadri Mangaluru", "location": "Sahyadri Campus, Adyar, Mangaluru", "website_url": "https://sahyadri.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0824-2277222", "kcet_code": "E044", "comedk_code": "E106", "nirf_rank": 155, "tier": "NAAC A Grade Autonomous", "kcet_fee_annual": 105000, "comedk_fee_annual": 225000, "mgmt_fee_annual": 360000, "hostel_fee_annual": 88000, "avg_placement_lpa": 7.4, "highest_placement_lpa": 30.0, "placement_rate_pct": 86.0, "kcet_cse_cutoff": 8500, "comedk_cse_cutoff": 11800, "cutoffs": {"General": 8500, "2A": 16000, "2B": 18000, "3A": 12500, "3B": 10800, "SC": 42000, "ST": 52000, "Cat-1": 22000}},
    {"id": "kar_yenepoya_moodbidri", "name": "Yenepoya Institute of Technology", "short_name": "Yenepoya Moodbidri", "location": "Niddodi, Moodbidri, Mangaluru", "website_url": "https://yit.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08258-262713", "kcet_code": "E045", "comedk_code": "E125", "nirf_rank": 198, "tier": "VTU Affiliated Coastal Institute", "kcet_fee_annual": 98000, "comedk_fee_annual": 205000, "mgmt_fee_annual": 290000, "hostel_fee_annual": 80000, "avg_placement_lpa": 5.4, "highest_placement_lpa": 19.0, "placement_rate_pct": 81.0, "kcet_cse_cutoff": 18000, "comedk_cse_cutoff": 24500, "cutoffs": {"General": 18000, "2A": 31000, "2B": 35000, "3A": 24000, "3B": 21000, "SC": 73000, "ST": 85000, "Cat-1": 37000}},
    {"id": "kar_canara_mangalore", "name": "Canara Engineering College", "short_name": "Canara Benjanapadavu", "location": "Benjanapadavu, Bantwal Tq, Mangaluru", "website_url": "https://canaraengg.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0824-2278666", "kcet_code": "E046", "comedk_code": "E031", "nirf_rank": 172, "tier": "NAAC Accredited Engineering College", "kcet_fee_annual": 102000, "comedk_fee_annual": 215000, "mgmt_fee_annual": 320000, "hostel_fee_annual": 82000, "avg_placement_lpa": 6.2, "highest_placement_lpa": 24.0, "placement_rate_pct": 84.0, "kcet_cse_cutoff": 13800, "comedk_cse_cutoff": 18800, "cutoffs": {"General": 13800, "2A": 24500, "2B": 27500, "3A": 19000, "3B": 16800, "SC": 61000, "ST": 73000, "Cat-1": 31000}},
    {"id": "kar_pace_mangalore", "name": "PA College of Engineering (PACE)", "short_name": "PACE Nadupadavu", "location": "Nadupadavu, Montepadav Post, Mangaluru", "website_url": "https://pace.edu.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0824-2284701", "kcet_code": "E047", "comedk_code": "E092", "nirf_rank": 202, "tier": "VTU Affiliated Engineering College", "kcet_fee_annual": 98000, "comedk_fee_annual": 205000, "mgmt_fee_annual": 290000, "hostel_fee_annual": 80000, "avg_placement_lpa": 5.2, "highest_placement_lpa": 18.0, "placement_rate_pct": 80.5, "kcet_cse_cutoff": 19000, "comedk_cse_cutoff": 25500, "cutoffs": {"General": 19000, "2A": 33000, "2B": 37000, "3A": 26000, "3B": 23000, "SC": 76000, "ST": 88000, "Cat-1": 40000}},
    {"id": "kar_vcet_puttur", "name": "Vivekananda College of Engineering & Tech (VCET)", "short_name": "VCET Puttur", "location": "Nehru Nagar, Puttur, Dakshina Kannada", "website_url": "https://vcetputtur.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08251-235955", "kcet_code": "E048", "comedk_code": "E123", "nirf_rank": 188, "tier": "VTU Affiliated Engineering Institute", "kcet_fee_annual": 95000, "comedk_fee_annual": 210000, "mgmt_fee_annual": 300000, "hostel_fee_annual": 75000, "avg_placement_lpa": 5.8, "highest_placement_lpa": 20.0, "placement_rate_pct": 82.0, "kcet_cse_cutoff": 15200, "comedk_cse_cutoff": 20500, "cutoffs": {"General": 15200, "2A": 26500, "2B": 29500, "3A": 20500, "3B": 18200, "SC": 64000, "ST": 76000, "Cat-1": 32500}},
    {"id": "kar_srinivas_mangalore", "name": "Srinivas Institute of Technology (SIT)", "short_name": "Srinivas Valachil", "location": "Valachil, Farangipete Post, Mangaluru", "website_url": "https://srinivasgroup.com", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0824-2274730", "kcet_code": "E049", "comedk_code": "E119", "nirf_rank": 192, "tier": "Srinivas University / KEA Seats", "kcet_fee_annual": 100000, "comedk_fee_annual": 210000, "mgmt_fee_annual": 300000, "hostel_fee_annual": 82000, "avg_placement_lpa": 5.6, "highest_placement_lpa": 21.0, "placement_rate_pct": 81.5, "kcet_cse_cutoff": 16500, "comedk_cse_cutoff": 22500, "cutoffs": {"General": 16500, "2A": 29000, "2B": 32000, "3A": 22500, "3B": 20000, "SC": 68000, "ST": 80000, "Cat-1": 35000}},
    {"id": "kar_alvas_moodbidri", "name": "Alva's Institute of Engineering & Technology (AIET)", "short_name": "Alvas Moodbidri", "location": "Shobhavana Campus, Mijar, Moodbidri", "website_url": "https://aiet.org.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08258-262725", "kcet_code": "E050", "comedk_code": "E003", "nirf_rank": 170, "tier": "NAAC Accredited Autonomous", "kcet_fee_annual": 102000, "comedk_fee_annual": 215000, "mgmt_fee_annual": 320000, "hostel_fee_annual": 80000, "avg_placement_lpa": 6.2, "highest_placement_lpa": 24.0, "placement_rate_pct": 83.5, "kcet_cse_cutoff": 12200, "comedk_cse_cutoff": 16800, "cutoffs": {"General": 12200, "2A": 21800, "2B": 24500, "3A": 17200, "3B": 15000, "SC": 57000, "ST": 69000, "Cat-1": 28000}},

    # E051 - E060+
    {"id": "kar_mite_moodbidri", "name": "Mangalore Institute of Technology & Engineering (MITE)", "short_name": "MITE Moodbidri", "location": "Badaga Mijar, Moodbidri, Mangaluru", "website_url": "https://mite.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08258-262695", "kcet_code": "E052", "comedk_code": "E076", "nirf_rank": 165, "tier": "NAAC A+ Autonomous Institute", "kcet_fee_annual": 105000, "comedk_fee_annual": 220000, "mgmt_fee_annual": 340000, "hostel_fee_annual": 85000, "avg_placement_lpa": 6.8, "highest_placement_lpa": 26.0, "placement_rate_pct": 85.0, "kcet_cse_cutoff": 11200, "comedk_cse_cutoff": 15800, "cutoffs": {"General": 11200, "2A": 20200, "2B": 22800, "3A": 15800, "3B": 13800, "SC": 53000, "ST": 64000, "Cat-1": 26500}},
    {"id": "kar_mce_hassan", "name": "Malnad College of Engineering (MCE)", "short_name": "MCE Hassan", "location": "Salagame Road, Hassan", "website_url": "https://mcehassan.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08172-245317", "kcet_code": "E054", "comedk_code": "E081", "nirf_rank": 142, "tier": "Top Govt Aided Autonomous", "kcet_fee_annual": 90000, "comedk_fee_annual": 215000, "mgmt_fee_annual": 330000, "hostel_fee_annual": 75000, "avg_placement_lpa": 7.2, "highest_placement_lpa": 28.0, "placement_rate_pct": 86.0, "kcet_cse_cutoff": 7500, "comedk_cse_cutoff": 10800, "cutoffs": {"General": 7500, "2A": 14500, "2B": 16200, "3A": 11200, "3B": 9600, "SC": 39000, "ST": 48000, "Cat-1": 19500}},
    {"id": "kar_gec_ramanagara", "name": "Government Engineering College (GEC Ramanagara)", "short_name": "GEC Ramanagara", "location": "Bilikale, Ramanagara", "website_url": "http://gecramanagara.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-27274004", "kcet_code": "E055", "comedk_code": "N/A (Govt)", "nirf_rank": 195, "tier": "Government Engineering College", "kcet_fee_annual": 35000, "comedk_fee_annual": 35000, "mgmt_fee_annual": 35000, "hostel_fee_annual": 40000, "avg_placement_lpa": 5.4, "highest_placement_lpa": 17.0, "placement_rate_pct": 81.5, "kcet_cse_cutoff": 16500, "comedk_cse_cutoff": 16500, "cutoffs": {"General": 16500, "2A": 29500, "2B": 32500, "3A": 22500, "3B": 20200, "SC": 68000, "ST": 80000, "Cat-1": 35500}},
    {"id": "kar_nie_north", "name": "The National Institute of Engineering (NIE Mysuru)", "short_name": "NIE South & North Mysuru", "location": "Manandavadi Road / Koorgalli, Mysuru", "website_url": "https://nie.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0821-2480478", "kcet_code": "E056", "comedk_code": "E085", "nirf_rank": 150, "tier": "Top Govt Aided Autonomous", "kcet_fee_annual": 95000, "comedk_fee_annual": 225000, "mgmt_fee_annual": 380000, "hostel_fee_annual": 90000, "avg_placement_lpa": 10.5, "highest_placement_lpa": 38.0, "placement_rate_pct": 88.5, "kcet_cse_cutoff": 3800, "comedk_cse_cutoff": 5500, "cutoffs": {"General": 3800, "2A": 8200, "2B": 9100, "3A": 6100, "3B": 5200, "SC": 24000, "ST": 32000, "Cat-1": 10500}},
    {"id": "kar_sjce", "name": "Sri Jayachamarajendra College of Engineering (SJCE / JSS STU)", "short_name": "SJCE Mysuru", "location": "Manasagangothri, Mysuru", "website_url": "https://jssstuniv.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0821-2548285", "kcet_code": "E057", "comedk_code": "E058", "nirf_rank": 140, "tier": "Top Govt Aided / Univ", "kcet_fee_annual": 98000, "comedk_fee_annual": 230000, "mgmt_fee_annual": 420000, "hostel_fee_annual": 95000, "avg_placement_lpa": 11.2, "highest_placement_lpa": 42.0, "placement_rate_pct": 90.5, "kcet_cse_cutoff": 2900, "comedk_cse_cutoff": 4200, "cutoffs": {"General": 2900, "2A": 6500, "2B": 7200, "3A": 4800, "3B": 4100, "SC": 21000, "ST": 29000, "Cat-1": 8200}},
    {"id": "kar_gec_chamarajnagar", "name": "Government Engineering College (GEC Chamarajanagar)", "short_name": "GEC Chamarajanagar", "location": "Bedarapura, Chamarajanagar", "website_url": "http://geccnr.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08226-222055", "kcet_code": "E058", "comedk_code": "N/A (Govt)", "nirf_rank": 200, "tier": "Government Engineering College", "kcet_fee_annual": 35000, "comedk_fee_annual": 35000, "mgmt_fee_annual": 35000, "hostel_fee_annual": 38000, "avg_placement_lpa": 5.1, "highest_placement_lpa": 16.0, "placement_rate_pct": 80.0, "kcet_cse_cutoff": 19800, "comedk_cse_cutoff": 19800, "cutoffs": {"General": 19800, "2A": 35000, "2B": 39000, "3A": 28000, "3B": 24500, "SC": 80000, "ST": 92000, "Cat-1": 42000}},
    {"id": "kar_gec_kushalnagar", "name": "Government Engineering College (GEC Kushalnagar)", "short_name": "GEC Kodagu", "location": "Kushalnagar, Kodagu District", "website_url": "http://geckushalnagar.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08276-274005", "kcet_code": "E059", "comedk_code": "N/A (Govt)", "nirf_rank": 198, "tier": "Government Engineering College", "kcet_fee_annual": 35000, "comedk_fee_annual": 35000, "mgmt_fee_annual": 35000, "hostel_fee_annual": 38000, "avg_placement_lpa": 5.2, "highest_placement_lpa": 16.5, "placement_rate_pct": 80.5, "kcet_cse_cutoff": 18800, "comedk_cse_cutoff": 18800, "cutoffs": {"General": 18800, "2A": 33500, "2B": 37500, "3A": 26500, "3B": 23500, "SC": 76000, "ST": 88000, "Cat-1": 39500}},
    {"id": "kar_gec_krpet", "name": "Government Engineering College (GEC KR Pet)", "short_name": "GEC Mandya KR Pet", "location": "Hemavathi Nagar, KR Pet, Mandya", "website_url": "http://geckrpet.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08230-262244", "kcet_code": "E060", "comedk_code": "N/A (Govt)", "nirf_rank": 204, "tier": "Government Engineering College", "kcet_fee_annual": 35000, "comedk_fee_annual": 35000, "mgmt_fee_annual": 35000, "hostel_fee_annual": 38000, "avg_placement_lpa": 5.0, "highest_placement_lpa": 15.0, "placement_rate_pct": 79.5, "kcet_cse_cutoff": 21000, "comedk_cse_cutoff": 21000, "cutoffs": {"General": 21000, "2A": 37000, "2B": 41000, "3A": 29500, "3B": 26000, "SC": 83000, "ST": 95000, "Cat-1": 44000}},
    {"id": "kar_acharya", "name": "Acharya Institute of Technology", "short_name": "Acharya Soladevanahalli", "location": "Soladevanahalli, Hesaraghatta Road, Bengaluru", "website_url": "https://www.acharya.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-23722222", "kcet_code": "E086", "comedk_code": "E086_COMEDK", "nirf_rank": 150, "tier": "NAAC A Grade Autonomous / VTU", "kcet_fee_annual": 105000, "comedk_fee_annual": 235000, "mgmt_fee_annual": 400000, "hostel_fee_annual": 110000, "avg_placement_lpa": 7.5, "highest_placement_lpa": 34.0, "placement_rate_pct": 86.0, "kcet_cse_cutoff": 9500, "comedk_cse_cutoff": 12500, "cutoffs": {"General": 9500, "2A": 18500, "2B": 20500, "3A": 14200, "3B": 12500, "SC": 48000, "ST": 58000, "Cat-1": 24000}},
    {"id": "kar_bmsit", "name": "BMS Institute of Technology & Management (BMSIT)", "short_name": "BMSIT Yelahanka", "location": "Yelahanka, Bengaluru", "website_url": "https://bmsit.ac.in", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-68730424", "kcet_code": "E092", "comedk_code": "E028", "nirf_rank": 145, "tier": "Top Private Autonomous", "kcet_fee_annual": 105000, "comedk_fee_annual": 235000, "mgmt_fee_annual": 420000, "hostel_fee_annual": 110000, "avg_placement_lpa": 9.5, "highest_placement_lpa": 44.0, "placement_rate_pct": 89.5, "kcet_cse_cutoff": 4200, "comedk_cse_cutoff": 5800, "cutoffs": {"General": 4200, "2A": 8500, "2B": 9400, "3A": 6500, "3B": 5800, "SC": 26000, "ST": 34000, "Cat-1": 11200}},
    {"id": "kar_rrce", "name": "Raja Rajeswari College of Engineering (RRCE)", "short_name": "RRCE Kumbalgodu", "location": "Kumbalgodu, Mysore Road, Bengaluru", "website_url": "https://www.rrce.org", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-080-28437124", "kcet_code": "E158_ALT", "comedk_code": "E099", "nirf_rank": 195, "tier": "NAAC A+ & NBA Accredited Autonomous", "kcet_fee_annual": 105000, "comedk_fee_annual": 220000, "mgmt_fee_annual": 320000, "hostel_fee_annual": 95000, "avg_placement_lpa": 5.5, "highest_placement_lpa": 24.0, "placement_rate_pct": 82.5, "kcet_cse_cutoff": 18500, "comedk_cse_cutoff": 24000, "cutoffs": {"General": 18500, "2A": 32000, "2B": 35000, "3A": 24000, "3B": 22000, "SC": 75000, "ST": 85000, "Cat-1": 38000}},
    {"id": "kar_mit_mysore", "name": "Maharaja Institute of Technology Mysore (MIT Mysore, Belawadi)", "short_name": "MIT Mysore (Belawadi)", "location": "Belawadi, Srirangapatna Tq, Mandya-Mysore Highway, Mysuru", "website_url": "https://mitmysore.in/", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-08236-292601", "kcet_code": "E158", "comedk_code": "E078", "pgcet_mba_code": "B219", "pgcet_mca_code": "C446", "nirf_rank": 175, "tier": "NAAC A Grade Autonomous / VTU", "kcet_fee_annual": 105000, "comedk_fee_annual": 225000, "mgmt_fee_annual": 320000, "hostel_fee_annual": 90000, "avg_placement_lpa": 6.2, "highest_placement_lpa": 28.0, "placement_rate_pct": 86.5, "kcet_cse_cutoff": 14500, "comedk_cse_cutoff": 19500, "cutoffs": {"General": 14500, "2A": 26000, "2B": 29000, "3A": 19500, "3B": 17800, "SC": 62000, "ST": 72000, "Cat-1": 31000}},
    {"id": "kar_mit_thandavapura", "name": "Maharaja Institute of Technology Thandavapura (MITT)", "short_name": "MIT Thandavapura", "location": "Thandavapura, Nanjangud Taluk, Mysuru", "website_url": "https://mitt.edu.in/", "govt_portal_url": GOVT_PORTALS["KEA_PORTAL"], "contact_phone": "+91-0821-2970170", "kcet_code": "E258", "comedk_code": "E082", "nirf_rank": 210, "tier": "VTU Affiliated Engineering Institute", "kcet_fee_annual": 102000, "comedk_fee_annual": 210000, "mgmt_fee_annual": 280000, "hostel_fee_annual": 85000, "avg_placement_lpa": 5.2, "highest_placement_lpa": 20.0, "placement_rate_pct": 80.0, "kcet_cse_cutoff": 22000, "comedk_cse_cutoff": 28000, "cutoffs": {"General": 22000, "2A": 38000, "2B": 42000, "3A": 29000, "3B": 26000, "SC": 85000, "ST": 95000, "Cat-1": 45000}}
]

def calculate_karnataka_scholarship(
    category: str,
    annual_income: float,
    is_kannada_medium: bool = False,
    is_rural: bool = False,
    kcet_rank: int = 5000,
    tuition_fee: float = 112000
):
    eligible_schemes = []
    ssp_waiver = 0.0
    tfw_waiver = 0.0
    hostel_allowance = 0.0

    if category in ["SC", "ST"]:
        if annual_income <= 2.5:
            ssp_waiver = tuition_fee
            eligible_schemes.append({
                "name": "SSP Karnataka Post-Matric SC/ST 100% Fee Reimbursement",
                "authority": "Social Welfare Dept, Govt of Karnataka",
                "benefit": f"100% Tuition Fee Waiver (INR {ssp_waiver:,.0f}/year)",
                "amount": ssp_waiver,
                "portal": GOVT_PORTALS["SSP_SCHOLARSHIP_PORTAL"],
                "documents_required": ["Caste Certificate", "Income Certificate (< 2.5L)", "KEA Allotment Letter", "Aadhaar Seeded Bank Account"]
            })
    elif category in ["Cat-1", "2A", "2B", "3A", "3B"]:
        if annual_income <= 2.5:
            ssp_waiver = min(tuition_fee, 60000.0)
            eligible_schemes.append({
                "name": "SSP Backward Classes Welfare Fee Concession (EPass)",
                "authority": "BCWD Karnataka",
                "benefit": f"Tuition Fee Reimbursement up to INR {ssp_waiver:,.0f}/year",
                "amount": ssp_waiver,
                "portal": GOVT_PORTALS["SSP_SCHOLARSHIP_PORTAL"],
                "documents_required": ["BCWD Income Certificate (< 2.5L)", "KEA Allotment Order", "SSLC Marksheet"]
            })

    if annual_income <= 8.0 and kcet_rank <= 15000:
        tfw_waiver = tuition_fee * 0.90
        eligible_schemes.append({
            "name": "AICTE Supernumerary Tuition Fee Waiver (TFW) Scheme",
            "authority": "Karnataka Examinations Authority (KEA)",
            "benefit": f"90% Tuition Fee Component Waiver (INR {tfw_waiver:,.0f}/year)",
            "amount": tfw_waiver,
            "portal": GOVT_PORTALS["KEA_PORTAL"],
            "documents_required": ["RD Income Certificate (< INR 8.0 Lakhs)", "Verification Slip"]
        })

    if annual_income <= 2.5 and category in ["Cat-1", "2A", "2B", "3A", "3B", "SC", "ST"]:
        hostel_allowance = 15000.0
        eligible_schemes.append({
            "name": "Vidyasiri Hostel Maintenance Allowance Scheme",
            "authority": "Dept of Backward Classes Welfare",
            "benefit": "INR 15,000 per annum (INR 1,500/month for 10 months)",
            "amount": hostel_allowance,
            "portal": GOVT_PORTALS["SSP_SCHOLARSHIP_PORTAL"],
            "documents_required": ["Hostel Admission Certificate", "Hostel Warden Verification"]
        })

    # Tuition waivers (SSP vs TFW) do not stack beyond 100% of tuition fee
    effective_tuition_waiver = min(tuition_fee, max(ssp_waiver, tfw_waiver))
    total_benefit = effective_tuition_waiver + hostel_allowance

    return {
        "candidate_category": category,
        "annual_income_lakhs": annual_income,
        "eligible_scholarships_count": len(eligible_schemes),
        "total_estimated_annual_benefit": total_benefit,
        "net_effective_fee": max(0.0, tuition_fee - effective_tuition_waiver),
        "schemes": eligible_schemes,
        "govt_portals": GOVT_PORTALS
    }

def get_karnataka_college_recommendations(
    search_query: str = None,
    entrance_exam: str = "KCET",
    rank: int = 2500,
    category: str = "General",
    preferred_branch: str = "CSE",
    max_budget: float = 999.0
):
    results = []
    sq_raw = search_query.strip() if search_query and search_query.strip() else None
    sq_upper = sq_raw.upper() if sq_raw else None
    sq_lower = sq_raw.lower() if sq_raw else None

    mult = BRANCH_MULTIPLIERS.get(preferred_branch, 1.0)
    branch_full_name = BRANCH_NAMES.get(preferred_branch, preferred_branch)

    # First Pass: Search strictly by KEA/KCET Code or COMEDK Code if E-code query is provided
    matched_colleges = []
    if sq_upper and re.match(r"^E\d+$", sq_upper):
        query_num = sq_upper[1:].lstrip("0") or "0"
        for c in KARNATAKA_COLLEGES:
            kcet_code = str(c.get("kcet_code", "")).upper()
            comedk_code = str(c.get("comedk_code", "")).upper()
            for code_str in (kcet_code, comedk_code):
                if code_str.startswith("E") and code_str[1:].isdigit():
                    if code_str == sq_upper or (code_str[1:].lstrip("0") or "0") == query_num:
                        matched_colleges.append(c)
                        break

    # Second Pass: Name, location, or partial code match if first pass returned nothing
    if not matched_colleges:
        for c in KARNATAKA_COLLEGES:
            if sq_lower:
                matches_name = (
                    sq_lower in c["name"].lower()
                    or sq_lower in c["short_name"].lower()
                    or sq_lower in c["id"].lower()
                    or sq_lower in c["location"].lower()
                )
                matches_code = (
                    sq_upper in str(c.get("kcet_code", "")).upper()
                    or sq_upper in str(c.get("comedk_code", "")).upper()
                    or sq_upper in str(c.get("pgcet_mba_code", "")).upper()
                    or sq_upper in str(c.get("pgcet_mca_code", "")).upper()
                )
                if not (matches_name or matches_code):
                    continue
            matched_colleges.append(c)

    for c in matched_colleges:
        # Exclude colleges that do not participate in COMEDK when browsing COMEDK quota
        if entrance_exam == "COMEDK" and not sq_raw and str(c.get("comedk_code", "")).startswith("N/A"):
            continue

        if entrance_exam == "KCET":
            base_cutoff = c["cutoffs"].get(category, c["kcet_cse_cutoff"])
            eff_cutoff = int(base_cutoff * mult)
            annual_fee = c["kcet_fee_annual"]
            display_code = c["kcet_code"]
        elif entrance_exam == "COMEDK":
            # COMEDK is general-merit (no KCET category reservation)
            comedk_code_str = str(c.get("comedk_code", "N/A"))
            if comedk_code_str.startswith("N/A"):
                eff_cutoff = 0
                annual_fee = c["kcet_fee_annual"]
                display_code = c["kcet_code"]
                prob_score = 0.0
                status = f"Not under COMEDK ({comedk_code_str})"
            else:
                eff_cutoff = int(c["comedk_cse_cutoff"] * mult)
                annual_fee = c["comedk_fee_annual"]
                display_code = comedk_code_str
        else:
            annual_fee = c["mgmt_fee_annual"]
            eff_cutoff = 999999
            display_code = c["kcet_code"]

        if not (entrance_exam == "COMEDK" and str(c.get("comedk_code", "N/A")).startswith("N/A")):
            if rank <= eff_cutoff:
                prob_score = 92.0
                status = f"Strong Admission Chance ({entrance_exam})"
            elif rank <= eff_cutoff * 1.35:
                prob_score = 68.0
                status = "Target Round 2 / Extended Round"
            else:
                prob_score = 30.0
                status = f"Reach / High Competition (Cutoff #{eff_cutoff:,})"

        results.append({
            "college_id": c["id"],
            "college_name": c["name"],
            "short_name": c["short_name"],
            "location": c["location"],
            "website_url": c["website_url"],
            "govt_portal_url": c["govt_portal_url"],
            "contact_phone": c["contact_phone"],
            "kcet_code": c["kcet_code"],
            "comedk_code": c.get("comedk_code", "N/A"),
            "display_code": display_code,
            "annual_fee": annual_fee,
            "pgcet_mba_code": c.get("pgcet_mba_code", "N/A"),
            "pgcet_mca_code": c.get("pgcet_mca_code", "N/A"),
            "nirf_rank": c["nirf_rank"],
            "tier": c["tier"],
            "entrance_exam": entrance_exam,
            "selected_branch": preferred_branch,
            "selected_branch_name": branch_full_name,
            "avg_placement_lpa": c["avg_placement_lpa"],
            "highest_placement_lpa": c["highest_placement_lpa"],
            "placement_rate_pct": c["placement_rate_pct"],
            "category_cutoff_rank": eff_cutoff,
            "admission_status": status,
            "match_score": round(prob_score, 1),
        })

    # When browsing by rank (no specific college search), return only reachable colleges
    if not sq_raw and entrance_exam != "Management":
        results = [r for r in results if r["match_score"] >= 68.0]

    # Sort by highest match probability first, then best NIRF rank
    results.sort(key=lambda x: (-x["match_score"], x["nirf_rank"]))
    return results

if __name__ == "__main__":
    res = get_karnataka_college_recommendations()
    print("TOTAL KARNATAKA KEA COLLEGES COUNT:", len(res))
