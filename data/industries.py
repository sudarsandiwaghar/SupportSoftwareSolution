"""
Support Software Solutions - Industry Classifications & Verified Client Portfolio
Strictly based on the 38 supplied client entries across 7 categories.
"""

INDUSTRIES = [
    {
        "id": "manufacturing",
        "slug": "manufacturing",
        "number": "01",
        "title": "Industrial Manufacturing & Metals",
        "short_title": "Manufacturing & Metals",
        "badge": "Primary Sector",
        "subtitle": "Billet tracking, production yield accounting, rolling mill management, and shop-floor automation.",
        "introduction": (
            "Support Software Solutions has provided software systems for steel rolling mills, "
            "bright steel processing plants, alloys forging, rubber molding, and component manufacturing operations. "
            "Our software architectures are designed to solve the practical demands of shop floors, from scrap recovery "
            "to finished goods dispatch."
        ),
        "services_areas": [
            "Bright Steel Division ERP",
            "Steel Rolling Mill Operations Management",
            "Alloys & Forging Production Records",
            "Furnace & Metallurgy Inventory Ledgers",
            "Industrial Scrap & Yield Variance Tracking",
            "Weighbridge and Gate Pass Integration",
        ],
        "core_modules": [
            {
                "name": "Raw Material Intake & Heat/Batch Tracking",
                "desc": "Logging incoming billets, bars, coils, and scrap with chemical/heat identification numbers.",
            },
            {
                "name": "Production Work Orders & Stage Inspection",
                "desc": "Stage-wise yield monitoring, burning loss calculations, and quality check records.",
            },
            {
                "name": "Finished Goods Dispatch & Weighbridge",
                "desc": "Automated gross/tare weight recording, delivery challans, and statutory gate passes.",
            },
            {
                "name": "Piece-Rate & Shift Payroll Engine",
                "desc": "Worker attendance, daily piece-rate output calculations, and shift allowance registers.",
            },
            {
                "name": "Quality Control & Rejection Ledgers",
                "desc": "Documenting scrap recycling, defect reasons, and customer test certificates.",
            },
        ],
        "capabilities": [
            "Multi-stage heat and batch billet tracking across furnace and mill operations",
            "Accurate burning loss, crop end recovery, and rolling mill yield calculations",
            "Real-time weighbridge interfacing for gross/tare dispatch automation",
            "Piece-rate worker payroll integrated directly with daily shift production sheets",
            "Supervisory Control and Data Acquisition (SCADA) telemetry integration for furnace lines where documented",
        ],
        "clients_count": 20,
        "clients": [
            {"name": "Globe Steels Private Ltd.", "note": "Steel manufacturing & rolling operations"},
            {"name": "Globe Components Private Ltd", "note": "Precision industrial component manufacturing"},
            {"name": "Magnatherm Alloys Pvt Ltd.", "note": "Alloys production & heat treatment"},
            {"name": "Sree Vignesh Packing Industries", "note": "Industrial packaging manufacturing"},
            {"name": "Sayee Leathers", "note": "Finished leather manufacturing & processing"},
            {"name": "INDUS TMT Industries", "note": "Steel rolling mill operations (Hosur)"},
            {"name": "Meton Industries", "note": "Industrial process engineering (Coimbatore)"},
            {"name": "Charvi Ring Products", "note": "Engineered ring products manufacturing"},
            {"name": "KVTS Industries", "note": "Manufacturing & industrial fabrication"},
            {"name": "Suresh Rubber Products", "note": "Rubber components & molding"},
            {"name": "Technel Industries", "note": "Industrial components & payroll systems"},
            {"name": "Sri Vinayaga Industries", "note": "Fabrication & machine works"},
            {"name": "Precision Bright Steel", "note": "Bright steel drawing & bar processing"},
            {"name": "Sri Kumaran Textiles", "note": "Textile processing & loom operations"},
            {"name": "Modforge Private Limited", "note": "Forging division & die manufacturing"},
            {"name": "Easteen Industries", "note": "Industrial manufacturing & production"},
            {"name": "Globe Special Steel Private Limited", "note": "Special steel alloy processing"},
            {
                "name": "Medfin Industries",
                "note": "Manufacturing operations (Pending company confirmation: Verification of manufacturing vs. medical device classification)",
                "pending_confirmation": True,
            },
            {"name": "Suryadev Alloys & Power Limited", "note": "Alloys manufacturing & power systems"},
            {"name": "Finex Industries", "note": "Industrial production & metal fabrication"},
        ],
    },
    {
        "id": "education",
        "slug": "education",
        "number": "02",
        "title": "Education & Institution Management",
        "short_title": "Education & Institutions",
        "badge": "Academic Automation",
        "subtitle": "Student lifecycle, multi-branch educational center automation, fee management, and academic examinations.",
        "introduction": (
            "Tailored administration platforms built for autonomous colleges of Arts & Science, Engineering institutions, "
            "and multi-branch educational training networks. The system streamlines admissions, attendance tracking, semester "
            "grading, and institutional accounting."
        ),
        "services_areas": [
            "Colleges Automation Systems (Arts & Science, Engineering)",
            "Multi-Branch Educational Center Accounting",
            "Admissions & Student Registry Portals",
            "Semester Examination & Mark Ledger Generation",
            "Fee Structure & Installment Receipting",
            "Hostel Accommodation & Ledger Maintenance",
        ],
        "core_modules": [
            {
                "name": "Student Information & Admission Registry",
                "desc": "Centralized student biographical data, academic records, and enrollment documentation.",
            },
            {
                "name": "Fee Collection, Dues & Receipting",
                "desc": "Multi-tier tuition fees, installment plans, concession ledgers, and receipt printing.",
            },
            {
                "name": "Attendance Tracking & Student Records",
                "desc": "Daily classroom attendance, condonation calculation, and parental communication.",
            },
            {
                "name": "Semester Examination & Grade Cards",
                "desc": "Internal assessment entry, final exam marks tabulation, and progress reports.",
            },
            {
                "name": "Hostel & Mess Account Management",
                "desc": "Room allocation, mess expense division, and student caution deposit ledgers.",
            },
        ],
        "capabilities": [
            "Configurable fee structures by department, quota, and scholarship entitlements",
            "Semester-wise marks registers, grade point averages, and academic transcript generation",
            "Multi-branch operational coordination for franchise education centers",
            "Hostel maintenance, mess billing division, and student room inventory",
        ],
        "clients_count": 3,
        "clients": [
            {"name": "Holy Cross College", "note": "Higher education autonomous college (Tamil Nadu)"},
            {
                "name": "UCMAS Educational (Chennai)",
                "note": "Educational training network center (Chennai location; presented as separate entry per supplied records)",
            },
            {
                "name": "UCMAS Educational (Bangalore)",
                "note": "Educational training network center (Bangalore location; presented as separate entry per supplied records)",
            },
        ],
    },
    {
        "id": "healthcare",
        "slug": "healthcare",
        "number": "03",
        "title": "Healthcare & Hospital Management",
        "short_title": "Healthcare & Hospitals",
        "badge": "Clinical Operations",
        "subtitle": "Patient records, clinical consultation flow, hospital ward maintenance, and pharmacy inventory.",
        "introduction": (
            "Specialized healthcare management solutions serving regional multi-specialty hospitals and outpatient clinics. "
            "The platform coordinates consultation token scheduling, patient visit histories, inpatient admissions, ward care, "
            "and medical billing."
        ),
        "services_areas": [
            "Hospital Maintenance & Ward Management",
            "Clinical Consultation & Patient Case Records",
            "Pharmacy Inventory & Expiry Tracking",
            "Inpatient Admission & Bed Allocation",
            "Medical Billing & Itemized Treatment Receipts",
        ],
        "core_modules": [
            {
                "name": "Outpatient Registration & Token Queue",
                "desc": "Fast patient check-in, token issuance, and specialty doctor appointment queueing.",
            },
            {
                "name": "Inpatient Admission & Ward Ledger",
                "desc": "Bed tracking, daily nursing care logs, surgery scheduling, and discharge summaries.",
            },
            {
                "name": "Medical Store & Pharmacy Inventory",
                "desc": "Batch-level drug tracking, expiry date monitoring, and automated dispensary reorders.",
            },
            {
                "name": "Consultation Rosters & Doctor Schedules",
                "desc": "Physician duty rotations, visit slot limits, and department revenue statistics.",
            },
            {
                "name": "Itemized Medical Billing & Cashier Desk",
                "desc": "Treatment packages, medicine billing, and cash/card ledger reconciliation.",
            },
        ],
        "capabilities": [
            "Rapid patient file retrieval and longitudinal consultation history review",
            "Bed allocation management across general wards, private rooms, and intensive care",
            "Pharmacy inventory control with automated low-stock and upcoming-expiry notifications",
            "Reconciliation of daily hospital revenue across OPD, IPD, and pharmacy counters",
        ],
        "clients_count": 2,
        "clients": [
            {"name": "DR.Jaganath Clinic", "note": "Clinical outpatient and consultation facility"},
            {"name": "Narayana Hospital", "note": "Regional hospital maintenance and clinical administration"},
        ],
    },
    {
        "id": "commercial",
        "slug": "commercial",
        "number": "04",
        "title": "Commercial Business & Accounting",
        "short_title": "Commercial & Accounting",
        "badge": "Commercial Enterprise",
        "subtitle": "Financial bookkeeping, day-to-day transaction ledgers, inventory control, and GST invoicing.",
        "introduction": (
            "Practical commercial accounting and inventory software engineered for wholesale traders, retail distributors, "
            "and commercial agencies. Our software ensures fast billing, ledger accuracy, cash-flow visibility, and statutory "
            "tax documentation."
        ),
        "services_areas": [
            "Commercial Financial Accounting & Day Books",
            "Wholesale Distribution & Commodity Billing",
            "Multi-Warehouse Inventory Stock Control",
            "Accounts Receivable, Payables & Aging Analysis",
            "Super Market & Retail Billing Packages",
        ],
        "core_modules": [
            {
                "name": "General Ledger & Financial Books",
                "desc": "Cash book, bank book, journal vouchers, trial balance, and balance sheet preparation.",
            },
            {
                "name": "Sales Order Management & GST Invoicing",
                "desc": "Compliant invoice generation with automated SGST/CGST/IGST calculations.",
            },
            {
                "name": "Vendor Purchase & Accounts Payable",
                "desc": "Purchase order tracking, goods receipt vouchers, and vendor payment schedules.",
            },
            {
                "name": "Multi-Warehouse Stock Movement",
                "desc": "Inter-branch stock transfers, re-order thresholds, and physical count adjustments.",
            },
            {
                "name": "Customer Accounts & Credit Aging",
                "desc": "Credit limit control, customer outstanding ledgers, and overdue reminders.",
            },
        ],
        "capabilities": [
            "High-speed transaction posting with full audit trail logging",
            "Real-time trial balance and profit-and-loss calculation for immediate operational reviews",
            "Accurate multi-item invoicing with automated discounts and tax splits",
            "Comprehensive customer aging reports to support timely collections",
        ],
        "clients_count": 6,
        "clients": [
            {"name": "Thirumagal Rice Merchant", "note": "Wholesale grain and rice commodity accounting"},
            {"name": "K.Subramaniyam & Co.", "note": "Commercial financial accounting and ledgers"},
            {"name": "Sri Balaji Agencies", "note": "Distribution agency operations & payroll package (Trivandrum)"},
            {"name": "A-Win Enterprises", "note": "Commercial trading and business solutions"},
            {"name": "Sree Associates", "note": "Business accounting and customer administration"},
            {"name": "AR Syndicate", "note": "Syndicate operations, accounts & trade ledgers"},
        ],
    },
    {
        "id": "engineering",
        "slug": "engineering",
        "number": "05",
        "title": "Engineering & Technical Solutions",
        "short_title": "Engineering & Technical",
        "badge": "Technical & Automation",
        "subtitle": "Supervisory telemetry, furnace monitoring, automated data acquisition, and technical AutoCAD drafting.",
        "introduction": (
            "Technical software solutions and digital drafting services for specialized engineering firms and industrial furnace "
            "manufacturers. SSS has delivered SCADA telemetry logging, equipment sensor monitoring, and engineering documentation "
            "for metallurgical plants."
        ),
        "services_areas": [
            "SCADA Telemetry & Sensor Data Acquisition",
            "Industrial Furnace & Thermal Monitoring Systems",
            "AutoCAD Technical Drafting & As-Built Digitization",
            "Metallurgy Equipment Quality Ledgers",
            "Precision Engineering Operations Support",
        ],
        "core_modules": [
            {
                "name": "Sensor Telemetry & Automated Logging",
                "desc": "Interfacing with hardware sensors to capture temperatures, pressures, and cycle times.",
            },
            {
                "name": "Furnace Thermal Control & Alarm Monitoring",
                "desc": "Real-time temperature profile monitoring and automated threshold breach alerts.",
            },
            {
                "name": "AutoCAD Technical Drafting & Conversions",
                "desc": "Converting legacy paper schematics into digital 2D/3D engineering layouts.",
            },
            {
                "name": "Metallurgy Testing & Inspection Records",
                "desc": "Tracking hardness, tensile strength, and metallurgical lab test parameters.",
            },
            {
                "name": "Equipment Calibration & Service Schedules",
                "desc": "Preventative maintenance logging and sensor calibration certificate archiving.",
            },
        ],
        "capabilities": [
            "Real-time sensor data logging for industrial furnace thermal cycles",
            "Automated alarm detection for equipment operating beyond safety parameters",
            "Accurate CAD layout drafting conforming to engineering standards",
            "Historical telemetry archiving to support quality certifications and process audits",
        ],
        "clients_count": 4,
        "clients": [
            {"name": "Fluidtherm Pvt Ltd", "note": "Furnace engineering & thermal process systems (Chennai)"},
            {"name": "Fluidtherm Design and Development", "note": "Specialized thermal design & engineering documentation"},
            {"name": "Chennai Metco", "note": "Metallurgical equipment & quality test systems"},
            {"name": "Pinnacle Hitech Industries", "note": "High-precision engineering and manufacturing systems"},
        ],
    },
    {
        "id": "jewellery",
        "slug": "jewellery",
        "number": "06",
        "title": "Jewellery & Gold Loan Management",
        "short_title": "Jewellery & Gold Loan",
        "badge": "Specialized Financial",
        "subtitle": "Pledge recording, interest calculation, ornament custody tracking, and loan redemption accounting.",
        "introduction": (
            "Specialized operational systems designed for retail jewellers and gold loan financing enterprises. The software "
            "manages the lifecycle of pledged ornaments, karat purity assessment, interest accrual, redemption, and statutory "
            "pawn registers."
        ),
        "services_areas": [
            "Gold Loan Pledge Tracking & Verification",
            "Daily & Monthly Interest Accrual Engines",
            "Retail Jewellery Sales & Weight Billing",
            "Pledge Custody & Vault Location Management",
            "Loan Redemption & Partial Settlement Receipts",
        ],
        "core_modules": [
            {
                "name": "Pledge Registration & Custody Ledger",
                "desc": "Recording customer identity, ornament description, gross/net weight, and karat rating.",
            },
            {
                "name": "Interest Computation & Scheme Configurator",
                "desc": "Configurable interest slabs, compound/simple rates, and penal interest rules.",
            },
            {
                "name": "Loan Redemption & Partial Releases",
                "desc": "Settlement of principal and interest with instant customer receipt generation.",
            },
            {
                "name": "Vault & Safe Box Location Management",
                "desc": "Tracking individual pledge packet locations within secure storage lockers.",
            },
            {
                "name": "Auction Notices & Defaulter Schedules",
                "desc": "Automated identification of matured loans and formal auction notice printing.",
            },
        ],
        "capabilities": [
            "Accurate purity and net gold weight calculation deducting stone weights",
            "Automated interest recalculation based on actual days elapsed and scheme parameters",
            "Secure vault index linking every pledge receipt to physical safe box locations",
            "Statutory pawn broking ledgers and audit registers ready for regulatory inspection",
        ],
        "clients_count": 2,
        "clients": [
            {"name": "Safa Jewellery", "note": "Retail jewellery sales, inventory and customer accounts"},
            {"name": "KGF Gold Loan Company", "note": "Gold loan financing, pledge accounts and interest ledgers"},
        ],
    },
    {
        "id": "advertising",
        "slug": "advertising",
        "number": "07",
        "title": "Advertising & Media Management",
        "short_title": "Advertising & Media",
        "badge": "Media Agency",
        "subtitle": "Release order tracking, media campaign budgeting, publisher billing, and agency client ledgers.",
        "introduction": (
            "Operational management software developed for advertising agencies and media release houses. SSS provides "
            "structured tracking from client campaign briefing to release order placement, vendor bill verification, and "
            "commission accounting."
        ),
        "services_areas": [
            "Advertising Campaign & Release Order Processing",
            "Media Vendor Rate Card Management",
            "Client Commercial Billing & Commission Ledgers",
            "Print & Outdoor Media Insertion Tracking",
            "Accounts Receivable & Outstanding Collection Logs",
        ],
        "core_modules": [
            {
                "name": "Campaign Briefing & Release Order Generator",
                "desc": "Specifying publication dates, column sizes, broadcast slots, and approved rates.",
            },
            {
                "name": "Publisher & Media Vendor Rate Master",
                "desc": "Managing contracted agency discounts, government rates, and commercial tariffs.",
            },
            {
                "name": "Client Invoicing & Proof Verification",
                "desc": "Billing clients with tear-sheet verification and statutory tax components.",
            },
            {
                "name": "Vendor Bill Audit & Payment Approvals",
                "desc": "Cross-verifying newspaper/media vendor bills against issued release orders.",
            },
            {
                "name": "Agency Receivables & Cash Flow Ledgers",
                "desc": "Monitoring client credit periods, agency commission margins, and day books.",
            },
        ],
        "capabilities": [
            "Accurate matching between client release orders and media supplier invoices",
            "Automated agency commission calculation and pass-through cost reporting",
            "Scheduled publication calendar ensuring error-free multi-channel ad runs",
            "Structured receivables tracking tailored to agency advertising credit cycles",
        ],
        "clients_count": 1,
        "clients": [
            {"name": "Abikiram Adds", "note": "Advertising agency accounts, release orders & client billing"},
        ],
    },
]

# Quick lookup dictionary by slug
INDUSTRIES_BY_SLUG = {ind["slug"]: ind for ind in INDUSTRIES}

# Total verified client count check
TOTAL_VERIFIED_CLIENTS = sum(ind["clients_count"] for ind in INDUSTRIES)
assert TOTAL_VERIFIED_CLIENTS == 38, f"Expected 38 clients, got {TOTAL_VERIFIED_CLIENTS}"

