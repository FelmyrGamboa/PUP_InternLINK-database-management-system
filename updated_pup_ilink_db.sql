-- --------------------------------------------------------
-- Host:                         reseau.proxy.rlwy.net
-- Server version:               8.4.13 - MySQL Community Server - GPL
-- Server OS:                    Linux
-- HeidiSQL Version:             12.22.1.841
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;


-- Dumping database structure for pup_ilink_db
CREATE DATABASE IF NOT EXISTS `pup_ilink_db` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `pup_ilink_db`;

-- Dumping structure for table pup_ilink_db.applications
CREATE TABLE IF NOT EXISTS `applications` (
  `application_id` int NOT NULL AUTO_INCREMENT,
  `student_no` char(12) COLLATE utf8mb4_general_ci NOT NULL,
  `opportunity_id` int NOT NULL,
  `date_applied` date NOT NULL DEFAULT (curdate()),
  `application_status` enum('accepted','pending','rejected','withdrawn') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'pending',
  `decided_by` int DEFAULT NULL,
  `decision_remarks` text COLLATE utf8mb4_general_ci,
  `decided_at` datetime DEFAULT NULL,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`application_id`),
  UNIQUE KEY `uq_applications_student_opp` (`student_no`,`opportunity_id`),
  KEY `fk_applications_opp` (`opportunity_id`),
  KEY `fk_applications_decider` (`decided_by`),
  KEY `idx_applications_status` (`application_status`),
  CONSTRAINT `fk_applications_decider` FOREIGN KEY (`decided_by`) REFERENCES `company_supervisors` (`supervisor_id`),
  CONSTRAINT `fk_applications_opp` FOREIGN KEY (`opportunity_id`) REFERENCES `internship_opportunities` (`opportunity_id`),
  CONSTRAINT `fk_applications_student` FOREIGN KEY (`student_no`) REFERENCES `students` (`student_no`),
  CONSTRAINT `chk_applications_decided` CHECK (((`application_status` not in (_utf8mb4'accepted',_utf8mb4'rejected')) or (`decided_by` is not null)))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.applications: ~0 rows (approximately)

-- Dumping structure for table pup_ilink_db.colleges
CREATE TABLE IF NOT EXISTS `colleges` (
  `college_code` char(10) COLLATE utf8mb4_general_ci NOT NULL,
  `college_name` varchar(150) COLLATE utf8mb4_general_ci DEFAULT NULL,
  PRIMARY KEY (`college_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.colleges: ~15 rows (approximately)
INSERT INTO `colleges` (`college_code`, `college_name`) VALUES
	('CADBE', 'College of Architecture, Design and the Built Environment'),
	('CAF', 'College of Accountancy and Finance'),
	('CAL', 'College of Arts and Letters'),
	('CBA', 'College of Business Administration'),
	('CCIS', 'College of Computer and Information Sciences'),
	('CE', 'College of Engineering'),
	('CHK', 'College of Human Kinetics'),
	('CL', 'College of Law'),
	('COC', 'College of Communication'),
	('COED', 'College of Education'),
	('CPSPA', 'College of Political Science and Public Administration'),
	('CS', 'College of Science'),
	('CSSD', 'College of Social Sciences and Development'),
	('CTHTM', 'College of Tourism, Hospitality and Transportation Management'),
	('ITECH', 'Institute of Technology');

-- Dumping structure for table pup_ilink_db.companies
CREATE TABLE IF NOT EXISTS `companies` (
  `company_id` int NOT NULL AUTO_INCREMENT,
  `company_name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `address` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `contact_email` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `contact_no` varchar(20) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `moa_start` date NOT NULL,
  `moa_end` date NOT NULL,
  `moa_file_path` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL DEFAULT '1',
  PRIMARY KEY (`company_id`),
  UNIQUE KEY `uq_companies_email` (`contact_email`),
  CONSTRAINT `chk_companies_moa_dates` CHECK ((`moa_end` > `moa_start`))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.companies: ~0 rows (approximately)

-- Dumping structure for table pup_ilink_db.company_supervisors
CREATE TABLE IF NOT EXISTS `company_supervisors` (
  `supervisor_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `user_role` enum('student','faculty','company','supervisor') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'supervisor',
  `company_id` int NOT NULL,
  `first_name` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `last_name` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `company_position` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `company_department` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `is_active` tinyint(1) NOT NULL DEFAULT '1',
  PRIMARY KEY (`supervisor_id`),
  UNIQUE KEY `uq_company_supervisors_user_id` (`user_id`),
  KEY `fk_supervisors_companies` (`company_id`),
  KEY `fk_company_supervisors_users` (`user_id`,`user_role`),
  CONSTRAINT `fk_company_supervisors_users` FOREIGN KEY (`user_id`, `user_role`) REFERENCES `users` (`user_id`, `user_role`),
  CONSTRAINT `fk_supervisors_companies` FOREIGN KEY (`company_id`) REFERENCES `companies` (`company_id`),
  CONSTRAINT `chk_supervisors_role` CHECK ((`user_role` in (_utf8mb4'company',_utf8mb4'supervisor')))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.company_supervisors: ~0 rows (approximately)

-- Dumping structure for table pup_ilink_db.departments
CREATE TABLE IF NOT EXISTS `departments` (
  `department_code` char(10) COLLATE utf8mb4_general_ci NOT NULL,
  `department_name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `college_code` char(10) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`department_code`),
  KEY `fk_department_college` (`college_code`),
  CONSTRAINT `fk_department_college` FOREIGN KEY (`college_code`) REFERENCES `colleges` (`college_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.departments: ~54 rows (approximately)
INSERT INTO `departments` (`department_code`, `department_name`, `college_code`) VALUES
	('CADBE-ARCH', 'Department of Architecture', 'CADBE'),
	('CADBE-EP', 'Department of Environmental Planning', 'CADBE'),
	('CADBE-ID', 'Department of Interior Design', 'CADBE'),
	('CAF-ACC', 'Department of Accountancy', 'CAF'),
	('CAF-BAMA', 'Department of Basic Accounting / Management Accounting', 'CAF'),
	('CAL-EFL', 'Department of English, Foreign Languages and Linguistics', 'CAL'),
	('CAL-FIL', 'Department of Filipinology', 'CAL'),
	('CAL-HP', 'Department of Humanities and Philosophy', 'CAL'),
	('CAL-PA', 'Department of Performing Arts', 'CAL'),
	('CBA-CSD', 'Department of Cooperatives and Social Development', 'CBA'),
	('CBA-ENT', 'Department of Entrepreneurship', 'CBA'),
	('CBA-FM', 'Department of Financial Management', 'CBA'),
	('CBA-HRM', 'Department of Human Resource Management', 'CBA'),
	('CBA-MM', 'Department of Marketing Management', 'CBA'),
	('CBA-OA', 'Department of Office Administration', 'CBA'),
	('CBA-REM', 'Department of Real Estate Management', 'CBA'),
	('CCIS-CS', 'Department of Computer Science', 'CCIS'),
	('CCIS-IT', 'Department of Information Technology', 'CCIS'),
	('CE-CIV', 'Department of Civil Engineering', 'CE'),
	('CE-CPE', 'Department of Computer Engineering', 'CE'),
	('CE-ECE', 'Department of Electronics Engineering', 'CE'),
	('CE-EE', 'Department of Electrical Engineering', 'CE'),
	('CE-ES', 'Department of Engineering Sciences', 'CE'),
	('CE-IE', 'Department of Industrial Engineering', 'CE'),
	('CE-ME', 'Department of Mechanical Engineering', 'CE'),
	('CE-RE', 'Department of Railway Engineering', 'CE'),
	('CHK-PP', 'Department of Professional Programs', 'CHK'),
	('CHK-SPE', 'Department of Service Physical Education', 'CHK'),
	('CHK-SS', 'Department of Sports Science', 'CHK'),
	('CL-LAW', 'Department of Law', 'CL'),
	('COC-APR', 'Department of Advertising and Public Relations', 'COC'),
	('COC-BC', 'Department of Broadcast Communication', 'COC'),
	('COC-CR', 'Department of Communication Research', 'COC'),
	('COC-JOUR', 'Department of Journalism', 'COC'),
	('COED-BTLE', 'Department of Business Technology and Livelihood Education', 'COED'),
	('COED-ECEE', 'Department of Early Childhood and Elementary Education', 'COED'),
	('COED-ESE', 'Department of Elementary and Secondary Education', 'COED'),
	('COED-LIS', 'Department of Library and Information Science', 'COED'),
	('CPSPA-PAG', 'Department of Public Administration and Governance', 'CPSPA'),
	('CPSPA-PE', 'Department of Political Economy', 'CPSPA'),
	('CPSPA-PS', 'Department of Political Science', 'CPSPA'),
	('CS-BIO', 'Department of Biology', 'CS'),
	('CS-CHEM', 'Department of Chemistry', 'CS'),
	('CS-FT', 'Department of Food Technology', 'CS'),
	('CS-MS', 'Department of Mathematics and Statistics', 'CS'),
	('CS-ND', 'Department of Nutrition and Dietetics', 'CS'),
	('CS-PS', 'Department of Physical Science', 'CS'),
	('CSSD-ECON', 'Department of Economics', 'CSSD'),
	('CSSD-HPS', 'Department of History and Philippine Studies', 'CSSD'),
	('CSSD-PSY', 'Department of Psychology', 'CSSD'),
	('CSSD-SA', 'Department of Sociology and Anthropology', 'CSSD'),
	('CTHTM-HM', 'Department of Hospitality Management', 'CTHTM'),
	('CTHTM-TTM', 'Department of Tourism and Transportation Management', 'CTHTM'),
	('ITECH-PROG', 'Institute of Technology Programs', 'ITECH');

-- Dumping structure for table pup_ilink_db.evaluations
CREATE TABLE IF NOT EXISTS `evaluations` (
  `evaluation_id` int NOT NULL AUTO_INCREMENT,
  `placement_id` int NOT NULL,
  `evaluator_id` int NOT NULL,
  `evaluator_role` enum('student','faculty','company','supervisor') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'supervisor',
  `evaluation_type` enum('company','adviser') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'company',
  `score` int NOT NULL,
  `comments` text COLLATE utf8mb4_general_ci,
  `date_evaluated` date NOT NULL DEFAULT (curdate()),
  PRIMARY KEY (`evaluation_id`),
  UNIQUE KEY `uq_evals_placement_type` (`placement_id`,`evaluation_type`),
  KEY `fk_evals_evaluator` (`evaluator_id`,`evaluator_role`),
  CONSTRAINT `fk_evals_evaluator` FOREIGN KEY (`evaluator_id`, `evaluator_role`) REFERENCES `users` (`user_id`, `user_role`),
  CONSTRAINT `fk_evals_placement` FOREIGN KEY (`placement_id`) REFERENCES `internship_placements` (`placement_id`),
  CONSTRAINT `chk_eval_role_type` CHECK ((((`evaluation_type` = _utf8mb4'company') and (`evaluator_role` = _utf8mb4'supervisor')) or ((`evaluation_type` = _utf8mb4'adviser') and (`evaluator_role` = _utf8mb4'faculty')))),
  CONSTRAINT `chk_eval_score` CHECK ((`score` between 1 and 100))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.evaluations: ~0 rows (approximately)

-- Dumping structure for table pup_ilink_db.faculties
CREATE TABLE IF NOT EXISTS `faculties` (
  `faculty_no` char(12) COLLATE utf8mb4_general_ci NOT NULL,
  `user_id` int NOT NULL,
  `user_role` enum('student','faculty','company','supervisor') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'faculty',
  `department_code` char(10) COLLATE utf8mb4_general_ci NOT NULL,
  `is_coordinator` tinyint(1) NOT NULL DEFAULT '0',
  PRIMARY KEY (`faculty_no`),
  UNIQUE KEY `uq_faculty_user_id` (`user_id`),
  KEY `fk_faculty_departments` (`department_code`),
  KEY `fk_faculty_users` (`user_id`,`user_role`),
  CONSTRAINT `fk_faculty_departments` FOREIGN KEY (`department_code`) REFERENCES `departments` (`department_code`),
  CONSTRAINT `fk_faculty_users` FOREIGN KEY (`user_id`, `user_role`) REFERENCES `users` (`user_id`, `user_role`),
  CONSTRAINT `chk_faculty_role` CHECK ((`user_role` = _utf8mb4'faculty'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.faculties: ~0 rows (approximately)

-- Dumping structure for table pup_ilink_db.internship_opportunities
CREATE TABLE IF NOT EXISTS `internship_opportunities` (
  `opportunity_id` int NOT NULL AUTO_INCREMENT,
  `company_id` int NOT NULL,
  `supervisor_id` int DEFAULT NULL,
  `reviewed_by` char(12) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `review_remarks` text COLLATE utf8mb4_general_ci,
  `title` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `opp_description` text COLLATE utf8mb4_general_ci,
  `qualifications` text COLLATE utf8mb4_general_ci,
  `skills` text COLLATE utf8mb4_general_ci,
  `responsibilities` text COLLATE utf8mb4_general_ci,
  `slots` int NOT NULL,
  `required_hours` int DEFAULT NULL,
  `location` varchar(150) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `work_mode` enum('onsite','remote','hybrid') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'onsite',
  `target_programs` json DEFAULT NULL,
  `application_deadline` date DEFAULT NULL,
  `opp_status` enum('pending_company','pending_coordinator','approved','active','filled','deactivated','rejected') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'pending_company',
  `created_at` timestamp NOT NULL DEFAULT (now()),
  `updated_at` timestamp NOT NULL DEFAULT (now()) ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`opportunity_id`),
  KEY `fk_opportunities_company` (`company_id`),
  KEY `fk_opportunities_supervisor` (`supervisor_id`),
  KEY `fk_opportunities_reviewer` (`reviewed_by`),
  KEY `idx_opportunities_status` (`opp_status`),
  CONSTRAINT `fk_opportunities_company` FOREIGN KEY (`company_id`) REFERENCES `companies` (`company_id`),
  CONSTRAINT `fk_opportunities_reviewer` FOREIGN KEY (`reviewed_by`) REFERENCES `faculties` (`faculty_no`),
  CONSTRAINT `fk_opportunities_supervisor` FOREIGN KEY (`supervisor_id`) REFERENCES `company_supervisors` (`supervisor_id`),
  CONSTRAINT `chk_opportunities_hours` CHECK ((`required_hours` > 0)),
  CONSTRAINT `chk_opportunities_reviewed` CHECK (((`opp_status` in (_utf8mb4'pending_company',_utf8mb4'pending_coordinator',_utf8mb4'deactivated')) or (`reviewed_by` is not null))),
  CONSTRAINT `chk_opportunities_slots` CHECK ((`slots` > 0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.internship_opportunities: ~0 rows (approximately)

-- Dumping structure for table pup_ilink_db.internship_placements
CREATE TABLE IF NOT EXISTS `internship_placements` (
  `placement_id` int NOT NULL AUTO_INCREMENT,
  `application_id` int NOT NULL,
  `adviser_id` char(12) COLLATE utf8mb4_general_ci NOT NULL,
  `supervisor_id` int NOT NULL,
  `start_date` date NOT NULL,
  `end_date` date NOT NULL,
  `required_hours` int NOT NULL,
  `placement_status` enum('completed','active','terminated') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'active',
  `hours_approved_by` int DEFAULT NULL,
  `hours_approved_at` datetime DEFAULT NULL,
  `confirmed_by` char(12) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `confirmed_at` datetime DEFAULT NULL,
  `certificate_no` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `date_issued` date DEFAULT NULL,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`placement_id`),
  UNIQUE KEY `uq_placements_application` (`application_id`),
  UNIQUE KEY `uq_placements_certificate` (`certificate_no`),
  KEY `fk_placements_adviser` (`adviser_id`),
  KEY `fk_placements_supervisor` (`supervisor_id`),
  KEY `fk_placements_confirmer` (`confirmed_by`),
  KEY `fk_placements_hours_approver` (`hours_approved_by`),
  KEY `idx_placements_status` (`placement_status`),
  CONSTRAINT `fk_placements_adviser` FOREIGN KEY (`adviser_id`) REFERENCES `faculties` (`faculty_no`),
  CONSTRAINT `fk_placements_application` FOREIGN KEY (`application_id`) REFERENCES `applications` (`application_id`),
  CONSTRAINT `fk_placements_confirmer` FOREIGN KEY (`confirmed_by`) REFERENCES `faculties` (`faculty_no`),
  CONSTRAINT `fk_placements_hours_approver` FOREIGN KEY (`hours_approved_by`) REFERENCES `company_supervisors` (`supervisor_id`),
  CONSTRAINT `fk_placements_supervisor` FOREIGN KEY (`supervisor_id`) REFERENCES `company_supervisors` (`supervisor_id`),
  CONSTRAINT `chk_certificate_pair` CHECK ((((`certificate_no` is null) and (`date_issued` is null)) or ((`certificate_no` is not null) and (`date_issued` is not null)))),
  CONSTRAINT `chk_hours_approval_pair` CHECK ((((`hours_approved_by` is null) and (`hours_approved_at` is null)) or ((`hours_approved_by` is not null) and (`hours_approved_at` is not null)))),
  CONSTRAINT `chk_placement_confirmed` CHECK (((`placement_status` <> _utf8mb4'completed') or (`confirmed_by` is not null))),
  CONSTRAINT `chk_placement_dates` CHECK ((`end_date` >= `start_date`)),
  CONSTRAINT `chk_placement_hours_approved` CHECK (((`placement_status` <> _utf8mb4'completed') or (`hours_approved_by` is not null))),
  CONSTRAINT `chk_req_hours` CHECK ((`required_hours` > 0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.internship_placements: ~0 rows (approximately)

-- Dumping structure for table pup_ilink_db.programs
CREATE TABLE IF NOT EXISTS `programs` (
  `program_code` char(10) COLLATE utf8mb4_general_ci NOT NULL,
  `program_name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `department_code` char(10) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`program_code`),
  KEY `fk_department_code` (`department_code`),
  CONSTRAINT `fk_department_code` FOREIGN KEY (`department_code`) REFERENCES `departments` (`department_code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.programs: ~64 rows (approximately)
INSERT INTO `programs` (`program_code`, `program_name`, `department_code`) VALUES
	('ABELS', 'Bachelor of Arts in English Language Studies', 'CAL-EFL'),
	('ABF', 'Bachelor of Arts in Filipinology', 'CAL-FIL'),
	('ABLCS', 'Bachelor of Arts in Literary and Cultural Studies', 'CAL-HP'),
	('ABPHILO', 'Bachelor of Arts in Philosophy', 'CAL-HP'),
	('ABS', 'Bachelor of Arts in Sociology', 'CSSD-SA'),
	('BABR', 'Bachelor of Arts in Broadcasting', 'COC-BC'),
	('BACR', 'Bachelor of Arts in Communication Research', 'COC-CR'),
	('BADPR', 'Bachelor in Advertising and Public Relations', 'COC-APR'),
	('BAH', 'Bachelor of Arts in History', 'CSSD-HPS'),
	('BAIS', 'Bachelor of Arts in International Studies', 'CPSPA-PS'),
	('BAJ', 'Bachelor of Arts in Journalism', 'COC-JOUR'),
	('BAPE', 'Bachelor of Arts in Political Economy', 'CPSPA-PE'),
	('BAPHS', 'Bachelor of Arts in Philippine Studies', 'CSSD-HPS'),
	('BAPS', 'Bachelor of Arts in Political Science', 'CPSPA-PS'),
	('BECEd', 'Bachelor of Early Childhood Education', 'COED-ECEE'),
	('BEEd', 'Bachelor of Elementary Education', 'COED-ESE'),
	('BHS', 'Bachelor in Human Services', 'CSSD-SA'),
	('BLIS', 'Bachelor of Library and Information Science', 'COED-LIS'),
	('BPA', 'Bachelor of Public Administration', 'CPSPA-PAG'),
	('BPE', 'Bachelor of Physical Education', 'CHK-PP'),
	('BPEA', 'Bachelor of Performing Arts major in Theater Arts', 'CAL-PA'),
	('BSA', 'Bachelor of Science in Accountancy', 'CAF-ACC'),
	('BSAPMATH', 'Bachelor of Science in Applied Mathematics', 'CS-MS'),
	('BSARCH', 'Bachelor of Science in Architecture', 'CADBE-ARCH'),
	('BSBAFM', 'Bachelor of Science in Business Administration major in Financial Management', 'CBA-FM'),
	('BSBAHRM', 'Bachelor of Science in Business Administration major in Human Resource Management', 'CBA-HRM'),
	('BSBAMM', 'Bachelor of Science in Business Administration major in Marketing Management', 'CBA-MM'),
	('BSBIO', 'Bachelor of Science in Biology', 'CS-BIO'),
	('BSCE', 'Bachelor of Science in Civil Engineering', 'CE-CIV'),
	('BSCHEM', 'Bachelor of Science in Chemistry', 'CS-CHEM'),
	('BSCpE', 'Bachelor of Science in Computer Engineering', 'CE-CPE'),
	('BSCS', 'Bachelor of Science in Computer Science', 'CCIS-CS'),
	('BSE', 'Bachelor of Science in Economics', 'CSSD-ECON'),
	('BSECE', 'Bachelor of Science in Electronics Engineering', 'CE-ECE'),
	('BSEd', 'Bachelor of Secondary Education (English, Mathematics, Science, Filipino, and Social Studies)', 'COED-ESE'),
	('BSEE', 'Bachelor of Science in Electrical Engineering', 'CE-EE'),
	('BSENTREP', 'Bachelor of Science in Entrepreneurship', 'CBA-ENT'),
	('BSEP', 'Bachelor of Science in Environmental Planning', 'CADBE-EP'),
	('BSESS', 'Bachelor of Science in Exercises and Sports', 'CHK-SS'),
	('BSFT', 'Bachelor of Science in Food Technology', 'CS-FT'),
	('BSHM', 'Bachelor of Science in Hospitality Management', 'CTHTM-HM'),
	('BSID', 'Bachelor of Science in Interior Design', 'CADBE-ID'),
	('BSIE', 'Bachelor of Science in Industrial Engineering', 'CE-IE'),
	('BSIT', 'Bachelor of Science in Information Technology', 'CCIS-IT'),
	('BSMA', 'Bachelor of Science in Management Accounting', 'CAF-BAMA'),
	('BSMATH', 'Bachelor of Science in Mathematics', 'CS-MS'),
	('BSME', 'Bachelor of Science in Mechanical Engineering', 'CE-ME'),
	('BSND', 'Bachelor of Science in Nutrition and Dietetics', 'CS-ND'),
	('BSOA', 'Bachelor of Science in Office Administration', 'CBA-OA'),
	('BSPHY', 'Bachelor of Science in Physics', 'CS-PS'),
	('BSPSY', 'Bachelor of Science in Psychology', 'CSSD-PSY'),
	('BSRE', 'Bachelor of Science in Railway Engineering', 'CE-RE'),
	('BSSTAT', 'Bachelor of Science in Statistics', 'CS-MS'),
	('BSSW', 'Bachelor of Science in Social Work', 'CSSD-SA'),
	('BSTM', 'Bachelor of Science in Tourism Management', 'CTHTM-TTM'),
	('BSTRM', 'Bachelor of Science in Transportation Management', 'CTHTM-TTM'),
	('BTLEd', 'Bachelor of Technology and Livelihood Education (Home Economics, Industrial Arts, and ICT)', 'COED-BTLE'),
	('DCET', 'Diploma in Computer Engineering Technology', 'ITECH-PROG'),
	('DECET', 'Diploma in Electronics Communications Engineering Technology', 'ITECH-PROG'),
	('DEET', 'Diploma in Electrical Engineering Technology', 'ITECH-PROG'),
	('DICT', 'Diploma in Information Communication Technology', 'ITECH-PROG'),
	('DMET', 'Diploma in Mechanical Engineering Technology', 'ITECH-PROG'),
	('DOMT', 'Diploma in Office Management Technology', 'ITECH-PROG'),
	('DRET', 'Diploma in Railway Engineering Technology', 'ITECH-PROG');

-- Dumping structure for table pup_ilink_db.progress_reports
CREATE TABLE IF NOT EXISTS `progress_reports` (
  `report_id` int NOT NULL AUTO_INCREMENT,
  `placement_id` int NOT NULL,
  `report_type` enum('daily','weekly') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'daily',
  `report_date` date NOT NULL DEFAULT (curdate()),
  `hours_rendered` decimal(5,2) DEFAULT NULL,
  `activities` text COLLATE utf8mb4_general_ci NOT NULL,
  `report_status` enum('pending','approved','rejected') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'pending',
  `supervisor_remarks` text COLLATE utf8mb4_general_ci,
  `reviewed_by` int DEFAULT NULL,
  `reviewed_at` datetime DEFAULT NULL,
  `submitted_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`report_id`),
  UNIQUE KEY `uq_reports_placement_type_date` (`placement_id`,`report_type`,`report_date`),
  KEY `fk_reports_reviewer` (`reviewed_by`),
  KEY `idx_reports_status` (`report_status`),
  CONSTRAINT `fk_reports_placement` FOREIGN KEY (`placement_id`) REFERENCES `internship_placements` (`placement_id`),
  CONSTRAINT `fk_reports_reviewer` FOREIGN KEY (`reviewed_by`) REFERENCES `company_supervisors` (`supervisor_id`),
  CONSTRAINT `chk_reports_hours` CHECK ((((`report_type` = _utf8mb4'daily') and (`hours_rendered` is not null) and (`hours_rendered` > 0) and (`hours_rendered` <= 24)) or ((`report_type` = _utf8mb4'weekly') and (`hours_rendered` is null)))),
  CONSTRAINT `chk_reports_monday` CHECK (((`report_type` = _utf8mb4'daily') or (weekday(`report_date`) = 0))),
  CONSTRAINT `chk_reports_reviewed` CHECK (((`report_status` = _utf8mb4'pending') or (`reviewed_by` is not null)))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.progress_reports: ~0 rows (approximately)

-- Dumping structure for table pup_ilink_db.requirements
CREATE TABLE IF NOT EXISTS `requirements` (
  `requirement_id` int NOT NULL AUTO_INCREMENT,
  `requirement_name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `req_description` text COLLATE utf8mb4_general_ci,
  `is_mandatory` tinyint(1) NOT NULL DEFAULT '0',
  `phase` enum('before','during','after') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'before',
  PRIMARY KEY (`requirement_id`),
  UNIQUE KEY `uq_requirements_name` (`requirement_name`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.requirements: ~8 rows (approximately)
INSERT INTO `requirements` (`requirement_id`, `requirement_name`, `req_description`, `is_mandatory`, `phase`) VALUES
	(1, 'Resume', 'Updated resume or CV of the student', 1, 'before'),
	(2, 'Parent/Guardian Waiver', 'Signed waiver from the parent or guardian', 1, 'before'),
	(3, 'Endorsement Letter', 'Letter from the college endorsing the student to the company', 1, 'before'),
	(4, 'Company Acceptance Letter', 'Letter from the company accepting the student', 1, 'before'),
	(5, 'Medical Certificate', 'Proof that the student is fit for the internship', 0, 'before'),
	(6, 'Daily Time Record (DTR)', 'Signed record of the hours rendered', 1, 'during'),
	(7, 'Narrative Report', 'Final report about what the student learned', 1, 'after'),
	(8, 'Certificate of Completion', 'Certificate given by the company', 0, 'after');

-- Dumping structure for table pup_ilink_db.section_assignments
CREATE TABLE IF NOT EXISTS `section_assignments` (
  `assignment_id` int NOT NULL AUTO_INCREMENT,
  `faculty_no` char(12) COLLATE utf8mb4_general_ci NOT NULL,
  `program_code` char(10) COLLATE utf8mb4_general_ci NOT NULL,
  `year_level` int NOT NULL,
  `section` varchar(10) COLLATE utf8mb4_general_ci NOT NULL,
  `assigned_by` char(12) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `assigned_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`assignment_id`),
  UNIQUE KEY `uq_section_one_adviser` (`program_code`,`year_level`,`section`),
  UNIQUE KEY `uq_section_with_adviser` (`program_code`,`year_level`,`section`,`faculty_no`),
  KEY `fk_section_assign_faculty` (`faculty_no`),
  KEY `fk_section_assign_by` (`assigned_by`),
  CONSTRAINT `fk_section_assign_by` FOREIGN KEY (`assigned_by`) REFERENCES `faculties` (`faculty_no`),
  CONSTRAINT `fk_section_assign_faculty` FOREIGN KEY (`faculty_no`) REFERENCES `faculties` (`faculty_no`),
  CONSTRAINT `fk_section_assign_program` FOREIGN KEY (`program_code`) REFERENCES `programs` (`program_code`),
  CONSTRAINT `chk_section_assign_year` CHECK ((`year_level` between 1 and 4))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.section_assignments: ~0 rows (approximately)

-- Dumping structure for table pup_ilink_db.students
CREATE TABLE IF NOT EXISTS `students` (
  `student_no` char(12) COLLATE utf8mb4_general_ci NOT NULL,
  `user_id` int NOT NULL,
  `user_role` enum('student','faculty','company','supervisor') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'student',
  `adviser_id` char(12) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `program_code` char(10) COLLATE utf8mb4_general_ci NOT NULL,
  `year_level` int NOT NULL,
  `section` varchar(10) COLLATE utf8mb4_general_ci NOT NULL,
  `contact_no` char(11) COLLATE utf8mb4_general_ci DEFAULT NULL,
  PRIMARY KEY (`student_no`),
  UNIQUE KEY `uq_students_user_id` (`user_id`),
  KEY `fk_students_programs` (`program_code`),
  KEY `fk_students_adviser` (`adviser_id`),
  KEY `fk_students_users` (`user_id`,`user_role`),
  KEY `fk_students_section_adviser` (`program_code`,`year_level`,`section`,`adviser_id`),
  CONSTRAINT `fk_students_adviser` FOREIGN KEY (`adviser_id`) REFERENCES `faculties` (`faculty_no`),
  CONSTRAINT `fk_students_programs` FOREIGN KEY (`program_code`) REFERENCES `programs` (`program_code`),
  CONSTRAINT `fk_students_section_adviser` FOREIGN KEY (`program_code`, `year_level`, `section`, `adviser_id`) REFERENCES `section_assignments` (`program_code`, `year_level`, `section`, `faculty_no`),
  CONSTRAINT `fk_students_users` FOREIGN KEY (`user_id`, `user_role`) REFERENCES `users` (`user_id`, `user_role`),
  CONSTRAINT `chk_students_contact` CHECK (regexp_like(`contact_no`,_utf8mb4'^[0-9]{11}$')),
  CONSTRAINT `chk_students_no` CHECK (regexp_like(`student_no`,_utf8mb4'^[0-9]{12}$')),
  CONSTRAINT `chk_students_role` CHECK ((`user_role` = _utf8mb4'student')),
  CONSTRAINT `chk_students_year` CHECK ((`year_level` between 1 and 4))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.students: ~0 rows (approximately)

-- Dumping structure for table pup_ilink_db.student_submissions
CREATE TABLE IF NOT EXISTS `student_submissions` (
  `submission_id` int NOT NULL AUTO_INCREMENT,
  `student_no` char(12) COLLATE utf8mb4_general_ci NOT NULL,
  `requirement_id` int NOT NULL,
  `file_path` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `date_submitted` date NOT NULL DEFAULT (curdate()),
  `submission_status` enum('pending','accepted','rejected') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'pending',
  `remarks` text COLLATE utf8mb4_general_ci,
  `reviewed_by` char(12) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`submission_id`),
  UNIQUE KEY `uq_submissions_student_req` (`student_no`,`requirement_id`),
  KEY `fk_submissions_requirement` (`requirement_id`),
  KEY `fk_submissions_reviewer` (`reviewed_by`),
  KEY `idx_submissions_status` (`submission_status`),
  CONSTRAINT `fk_submissions_requirement` FOREIGN KEY (`requirement_id`) REFERENCES `requirements` (`requirement_id`),
  CONSTRAINT `fk_submissions_reviewer` FOREIGN KEY (`reviewed_by`) REFERENCES `faculties` (`faculty_no`),
  CONSTRAINT `fk_submissions_student` FOREIGN KEY (`student_no`) REFERENCES `students` (`student_no`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.student_submissions: ~0 rows (approximately)

-- Dumping structure for table pup_ilink_db.users
CREATE TABLE IF NOT EXISTS `users` (
  `user_id` int NOT NULL AUTO_INCREMENT,
  `email` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `password_hash` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `first_name` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `last_name` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `user_role` enum('student','faculty','company','supervisor') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'student',
  `account_status` enum('pending','active','inactive','suspended') COLLATE utf8mb4_general_ci NOT NULL DEFAULT 'pending',
  `must_change_password` tinyint(1) NOT NULL DEFAULT '1',
  `token_hash` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `token_expires_at` datetime DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`user_id`),
  UNIQUE KEY `uq_users_email` (`email`),
  UNIQUE KEY `uq_users_id_role` (`user_id`,`user_role`),
  CONSTRAINT `chk_users_email` CHECK ((`email` like _utf8mb4'%_@_%._%'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Dumping data for table pup_ilink_db.users: ~0 rows (approximately)

-- Dumping structure for view pup_ilink_db.v_company_partnership
-- Creating temporary table to overcome VIEW dependency errors
CREATE TABLE `v_company_partnership` (
	`company_id` INT NOT NULL,
	`company_name` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_general_ci',
	`moa_start` DATE NOT NULL,
	`moa_end` DATE NOT NULL,
	`moa_file_path` VARCHAR(1) NULL COLLATE 'utf8mb4_general_ci',
	`days_until_moa_end` INT NULL,
	`partnership_status` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_0900_ai_ci',
	`moa_status` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_0900_ai_ci'
);

-- Dumping structure for view pup_ilink_db.v_student_placement_status
-- Creating temporary table to overcome VIEW dependency errors
CREATE TABLE `v_student_placement_status` (
	`student_no` CHAR(12) NOT NULL COLLATE 'utf8mb4_general_ci',
	`adviser_id` CHAR(12) NULL COLLATE 'utf8mb4_general_ci',
	`program_code` CHAR(10) NOT NULL COLLATE 'utf8mb4_general_ci',
	`year_level` INT NOT NULL,
	`section` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_general_ci',
	`placement_status` VARCHAR(1) NOT NULL COLLATE 'utf8mb4_0900_ai_ci'
);

-- Dumping structure for view pup_ilink_db.v_student_visible_evaluations
-- Creating temporary table to overcome VIEW dependency errors
CREATE TABLE `v_student_visible_evaluations` (
	`student_no` CHAR(12) NOT NULL COLLATE 'utf8mb4_general_ci',
	`placement_id` INT NOT NULL,
	`evaluation_type` ENUM('company','adviser') NOT NULL COLLATE 'utf8mb4_general_ci',
	`score` INT NOT NULL,
	`comments` TEXT NULL COLLATE 'utf8mb4_general_ci',
	`date_evaluated` DATE NOT NULL
);

-- Removing temporary table and create final VIEW structure
DROP TABLE IF EXISTS `v_company_partnership`;
CREATE ALGORITHM=UNDEFINED SQL SECURITY DEFINER VIEW `v_company_partnership` AS select `c`.`company_id` AS `company_id`,`c`.`company_name` AS `company_name`,`c`.`moa_start` AS `moa_start`,`c`.`moa_end` AS `moa_end`,`c`.`moa_file_path` AS `moa_file_path`,(to_days(`c`.`moa_end`) - to_days(curdate())) AS `days_until_moa_end`,(case when (`c`.`is_active` = 0) then 'inactive' when (`c`.`moa_end` < curdate()) then 'paused' else 'active' end) AS `partnership_status`,(case when (`c`.`moa_end` < curdate()) then 'expired' when (`c`.`moa_end` <= (curdate() + interval 30 day)) then 'expiring_soon' else 'valid' end) AS `moa_status` from `companies` `c`
;

-- Removing temporary table and create final VIEW structure
DROP TABLE IF EXISTS `v_student_placement_status`;
CREATE ALGORITHM=UNDEFINED SQL SECURITY DEFINER VIEW `v_student_placement_status` AS select `s`.`student_no` AS `student_no`,`s`.`adviser_id` AS `adviser_id`,`s`.`program_code` AS `program_code`,`s`.`year_level` AS `year_level`,`s`.`section` AS `section`,(case when exists(select 1 from (`applications` `a` join `internship_placements` `p` on((`p`.`application_id` = `a`.`application_id`))) where ((`a`.`student_no` = `s`.`student_no`) and (`p`.`placement_status` = 'active'))) then 'active' when exists(select 1 from (`applications` `a` join `internship_placements` `p` on((`p`.`application_id` = `a`.`application_id`))) where ((`a`.`student_no` = `s`.`student_no`) and (`p`.`placement_status` = 'completed'))) then 'completed' when exists(select 1 from `applications` `a` where ((`a`.`student_no` = `s`.`student_no`) and (`a`.`application_status` = 'pending'))) then 'applied' else 'not_placed' end) AS `placement_status` from `students` `s`
;

-- Removing temporary table and create final VIEW structure
DROP TABLE IF EXISTS `v_student_visible_evaluations`;
CREATE ALGORITHM=UNDEFINED SQL SECURITY DEFINER VIEW `v_student_visible_evaluations` AS select `a`.`student_no` AS `student_no`,`e`.`placement_id` AS `placement_id`,`e`.`evaluation_type` AS `evaluation_type`,`e`.`score` AS `score`,`e`.`comments` AS `comments`,`e`.`date_evaluated` AS `date_evaluated` from ((`evaluations` `e` join `internship_placements` `p` on((`p`.`placement_id` = `e`.`placement_id`))) join `applications` `a` on((`a`.`application_id` = `p`.`application_id`))) where (`p`.`placement_status` = 'completed')
;

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
