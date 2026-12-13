-- MySQL dump 10.13  Distrib 5.7.24, for osx11.1 (x86_64)
--
-- Host: 127.0.0.1    Database: marathon_training
-- ------------------------------------------------------
-- Server version	26.7.0

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Dumping data for table `runner`
--

LOCK TABLES `runner` WRITE;
/*!40000 ALTER TABLE `runner` DISABLE KEYS */;
INSERT INTO `runner` VALUES (1,'Ryan','Toy',20,'Beginner',5.00,3.10,540),(2,'Matias','de Cardenas',21,'Intermediate',0.00,11.00,480),(3,'Kyle','Zhou',20,'Advanced',40.00,26.20,420),(4,'Joe','Durante',22,'Advanced',30.00,10.00,410),(5,'Jack','Robinson',23,'Beginner',12.00,5.00,630);
/*!40000 ALTER TABLE `runner` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `race`
--

LOCK TABLES `race` WRITE;
/*!40000 ALTER TABLE `race` DISABLE KEYS */;
INSERT INTO `race` VALUES (1,'Atlanta Marathon','07:00:00','2027-03-06',26.22,'Atlanta'),(2,'Chicago Marathon','07:30:00','2027-10-10',26.22,'Chicago'),(3,'Boston Marathon','09:00:00','2027-04-19',26.22,'Boston'),(4,'Atlanta Half Marathon','07:00:00','2027-03-07',13.11,'Atlanta'),(5,'Peachtree Road Race','07:00:00','2027-07-04',6.21,'Atlanta');
/*!40000 ALTER TABLE `race` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `workout_type`
--

LOCK TABLES `workout_type` WRITE;
/*!40000 ALTER TABLE `workout_type` DISABLE KEYS */;
INSERT INTO `workout_type` VALUES (1,'Easy Run','Build aerobic endurance','Low'),(2,'Long Run','Build endurance over longer distances','Low'),(3,'Tempo Run','Improve sustained running speed','High'),(4,'Intervals','Repeated fast efforts with recovery periods','High'),(5,'Recovery Run','Promote recovery between harder workouts','Low'),(6,'Race Pace','Practice target race pace','Medium');
/*!40000 ALTER TABLE `workout_type` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `training_plan`
--

LOCK TABLES `training_plan` WRITE;
/*!40000 ALTER TABLE `training_plan` DISABLE KEYS */;
INSERT INTO `training_plan` VALUES (1,1,4,7200,'2026-11-16',3),(2,2,1,14400,'2026-11-16',4),(3,3,3,10800,'2026-11-16',5),(4,4,1,11700,'2026-11-16',5),(5,5,5,3600,'2026-11-16',3);
/*!40000 ALTER TABLE `training_plan` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `planned_workout`
--

LOCK TABLES `planned_workout` WRITE;
/*!40000 ALTER TABLE `planned_workout` DISABLE KEYS */;
INSERT INTO `planned_workout` VALUES (1,1,1,'2026-11-16',1.50,600,'Maintain conversational pace'),(2,1,1,'2026-11-18',1.50,600,'Run at a comfortable effort'),(3,1,2,'2026-11-22',2.00,630,'Focus on endurance'),(4,1,1,'2026-11-23',1.50,600,'Maintain conversational pace'),(5,1,1,'2026-11-25',1.50,600,'Run at a comfortable effort'),(6,1,5,'2026-11-29',5.00,749,'Maintain a steady effort'),(7,2,1,'2026-11-16',1.00,NULL,'Easy run with walking breaks'),(8,2,1,'2026-11-18',1.00,NULL,'Maintain comfortable effort'),(9,2,5,'2026-11-20',1.00,NULL,'Light recovery run'),(10,2,2,'2026-11-22',1.50,NULL,'Focus on endurance'),(11,2,1,'2026-11-23',1.00,NULL,'Easy effort'),(12,2,1,'2026-11-25',1.50,NULL,'Maintain comfortable effort'),(13,2,5,'2026-11-27',1.00,NULL,'Light recovery run'),(14,2,2,'2026-11-29',1.50,NULL,'Focus on endurance'),(15,3,1,'2026-11-16',5.00,480,'Easy aerobic run'),(16,3,4,'2026-11-17',5.00,420,'Six 800m intervals'),(17,3,5,'2026-11-19',4.00,510,'Recovery effort'),(18,3,3,'2026-11-20',4.00,435,'Sustained tempo effort'),(19,3,2,'2026-11-22',10.00,480,'Steady long run'),(20,3,1,'2026-11-23',5.00,480,'Easy aerobic run'),(21,3,4,'2026-11-24',6.00,420,'Four mile intervals'),(22,3,5,'2026-11-26',4.00,510,'Recovery effort'),(23,3,3,'2026-11-27',6.00,435,'Sustained tempo effort'),(24,3,2,'2026-11-29',11.00,480,'Steady long run'),(25,4,1,'2026-11-16',5.00,460,'Easy aerobic run'),(26,4,4,'2026-11-17',5.00,390,'Six 800m intervals'),(27,4,5,'2026-11-19',4.00,480,'Recovery run'),(28,4,3,'2026-11-20',6.00,420,'Tempo effort'),(29,4,2,'2026-11-22',10.00,470,'Comfortable long run'),(30,4,1,'2026-11-23',5.00,460,'Easy aerobic run'),(31,4,4,'2026-11-24',6.00,390,'Interval session'),(32,4,5,'2026-11-26',4.00,480,'Recovery run'),(33,4,6,'2026-11-27',6.00,446,'Practice marathon pace'),(34,4,2,'2026-11-29',2.00,470,'Comfortable long run'),(35,5,1,'2026-11-16',3.00,630,'Easy aerobic run'),(36,5,1,'2026-11-18',4.00,630,'Comfortable effort'),(37,5,2,'2026-11-22',5.00,650,'Steady long run'),(38,5,1,'2026-11-23',5.00,630,'Easy aerobic run'),(39,5,1,'2026-11-25',4.00,630,'Comfortable effort'),(40,5,2,'2026-11-29',6.00,650,'Steady long run'),(54,3,1,'2026-12-12',7.00,472,'Week 1 - Easy Run'),(55,3,3,'2026-12-13',7.00,412,'Week 1 - Tempo Run'),(56,3,1,'2026-12-15',7.00,472,'Week 1 - Easy Run'),(57,3,1,'2026-12-16',7.00,472,'Week 1 - Easy Run'),(58,3,2,'2026-12-18',12.00,457,'Week 1 - Long Run'),(59,3,1,'2026-12-19',7.35,472,'Week 2 - Easy Run'),(60,3,3,'2026-12-20',7.35,412,'Week 2 - Tempo Run'),(61,3,1,'2026-12-22',7.35,472,'Week 2 - Easy Run'),(62,3,1,'2026-12-23',7.35,472,'Week 2 - Easy Run'),(63,3,2,'2026-12-25',12.60,457,'Week 2 - Long Run'),(64,3,1,'2026-12-26',7.72,472,'Week 3 - Easy Run'),(65,3,3,'2026-12-27',7.72,412,'Week 3 - Tempo Run'),(66,3,1,'2026-12-29',7.72,472,'Week 3 - Easy Run'),(67,3,1,'2026-12-30',7.72,472,'Week 3 - Easy Run'),(68,3,2,'2027-01-01',13.23,457,'Week 3 - Long Run'),(69,3,1,'2027-01-02',6.48,472,'Week 4 - Easy Run'),(70,3,3,'2027-01-03',6.48,412,'Week 4 - Tempo Run'),(71,3,1,'2027-01-05',6.48,472,'Week 4 - Easy Run'),(72,3,1,'2027-01-06',6.48,472,'Week 4 - Easy Run'),(73,3,2,'2027-01-08',11.11,457,'Week 4 - Long Run'),(74,3,1,'2027-01-09',8.10,472,'Week 5 - Easy Run'),(75,3,3,'2027-01-10',8.10,412,'Week 5 - Tempo Run'),(76,3,1,'2027-01-12',8.10,472,'Week 5 - Easy Run'),(77,3,1,'2027-01-13',8.10,472,'Week 5 - Easy Run'),(78,3,2,'2027-01-15',13.89,457,'Week 5 - Long Run'),(79,3,1,'2027-01-16',8.51,472,'Week 6 - Easy Run'),(80,3,3,'2027-01-17',8.51,412,'Week 6 - Tempo Run'),(81,3,1,'2027-01-19',8.51,472,'Week 6 - Easy Run'),(82,3,1,'2027-01-20',8.51,472,'Week 6 - Easy Run'),(83,3,2,'2027-01-22',14.59,457,'Week 6 - Long Run'),(84,3,1,'2027-01-23',8.93,472,'Week 7 - Easy Run'),(85,3,3,'2027-01-24',8.93,412,'Week 7 - Tempo Run'),(86,3,1,'2027-01-26',8.93,472,'Week 7 - Easy Run'),(87,3,1,'2027-01-27',8.93,472,'Week 7 - Easy Run'),(88,3,2,'2027-01-29',15.31,457,'Week 7 - Long Run'),(89,3,1,'2027-01-30',7.50,472,'Week 8 - Easy Run'),(90,3,3,'2027-01-31',7.50,412,'Week 8 - Tempo Run'),(91,3,1,'2027-02-02',7.50,472,'Week 8 - Easy Run'),(92,3,1,'2027-02-03',7.50,472,'Week 8 - Easy Run'),(93,3,2,'2027-02-05',12.86,457,'Week 8 - Long Run'),(94,3,1,'2027-02-06',9.38,472,'Week 9 - Easy Run'),(95,3,3,'2027-02-07',9.38,412,'Week 9 - Tempo Run'),(96,3,1,'2027-02-09',9.38,472,'Week 9 - Easy Run'),(97,3,1,'2027-02-10',9.38,472,'Week 9 - Easy Run'),(98,3,2,'2027-02-12',16.08,457,'Week 9 - Long Run'),(99,3,1,'2027-02-13',9.85,472,'Week 10 - Easy Run'),(100,3,3,'2027-02-14',9.85,412,'Week 10 - Tempo Run'),(101,3,1,'2027-02-16',9.85,472,'Week 10 - Easy Run'),(102,3,1,'2027-02-17',9.85,472,'Week 10 - Easy Run'),(103,3,2,'2027-02-19',16.88,457,'Week 10 - Long Run'),(104,3,1,'2027-02-20',10.34,472,'Week 11 - Easy Run'),(105,3,3,'2027-02-21',10.34,412,'Week 11 - Tempo Run'),(106,3,1,'2027-02-23',10.34,472,'Week 11 - Easy Run'),(107,3,1,'2027-02-24',10.34,472,'Week 11 - Easy Run'),(108,3,2,'2027-02-26',17.73,457,'Week 11 - Long Run'),(109,3,1,'2027-02-27',8.69,472,'Week 12 - Easy Run'),(110,3,3,'2027-02-28',8.69,412,'Week 12 - Tempo Run'),(111,3,1,'2027-03-02',8.69,472,'Week 12 - Easy Run'),(112,3,1,'2027-03-03',8.69,472,'Week 12 - Easy Run'),(113,3,2,'2027-03-05',14.89,457,'Week 12 - Long Run'),(114,3,1,'2027-03-06',10.86,472,'Week 13 - Easy Run'),(115,3,3,'2027-03-07',10.86,412,'Week 13 - Tempo Run'),(116,3,1,'2027-03-09',10.86,472,'Week 13 - Easy Run'),(117,3,1,'2027-03-10',10.86,472,'Week 13 - Easy Run'),(118,3,2,'2027-03-12',18.61,457,'Week 13 - Long Run'),(119,3,1,'2027-03-13',11.40,472,'Week 14 - Easy Run'),(120,3,3,'2027-03-14',11.40,412,'Week 14 - Tempo Run'),(121,3,1,'2027-03-16',11.40,472,'Week 14 - Easy Run'),(122,3,1,'2027-03-17',11.40,472,'Week 14 - Easy Run'),(123,3,2,'2027-03-19',19.55,457,'Week 14 - Long Run'),(124,3,1,'2027-03-20',11.97,472,'Week 15 - Easy Run'),(125,3,3,'2027-03-21',11.97,412,'Week 15 - Tempo Run'),(126,3,1,'2027-03-23',11.97,472,'Week 15 - Easy Run'),(127,3,1,'2027-03-24',11.97,472,'Week 15 - Easy Run'),(128,3,2,'2027-03-26',20.00,457,'Week 15 - Long Run'),(129,3,1,'2027-03-27',10.06,472,'Week 16 - Easy Run'),(130,3,3,'2027-03-28',10.06,412,'Week 16 - Tempo Run'),(131,3,1,'2027-03-30',10.06,472,'Week 16 - Easy Run'),(132,3,1,'2027-03-31',10.06,472,'Week 16 - Easy Run'),(133,3,2,'2027-04-02',17.24,457,'Week 16 - Long Run'),(134,3,1,'2027-04-03',9.43,472,'Week 17 - Easy Run'),(135,3,3,'2027-04-04',9.43,412,'Week 17 - Tempo Run'),(136,3,1,'2027-04-06',9.43,472,'Week 17 - Easy Run'),(137,3,1,'2027-04-07',9.43,472,'Week 17 - Easy Run'),(138,3,2,'2027-04-09',16.16,457,'Week 17 - Long Run'),(139,3,1,'2027-04-10',6.29,472,'Week 18 - Easy Run'),(140,3,3,'2027-04-11',6.29,412,'Week 18 - Tempo Run'),(141,3,1,'2027-04-13',6.29,472,'Week 18 - Easy Run'),(142,3,1,'2027-04-14',6.29,472,'Week 18 - Easy Run'),(143,3,2,'2027-04-16',10.78,457,'Week 18 - Long Run');
/*!40000 ALTER TABLE `planned_workout` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `completed_workout`
--

LOCK TABLES `completed_workout` WRITE;
/*!40000 ALTER TABLE `completed_workout` DISABLE KEYS */;
INSERT INTO `completed_workout` VALUES (1,1,'2026-11-16',1.50,920,145,4),(2,2,'2026-11-18',1.60,950,148,5),(3,3,'2026-11-22',2.00,1280,152,6),(4,4,'2026-11-24',1.40,850,143,4),(5,7,'2026-11-16',1.00,660,140,4),(6,8,'2026-11-18',1.20,750,145,5),(7,10,'2026-11-22',1.50,960,150,6),(8,15,'2026-11-16',5.20,2450,142,3),(9,16,'2026-11-17',5.00,2100,172,8),(10,17,'2026-11-19',4.00,2050,135,2),(11,19,'2026-11-22',10.50,5040,151,6),(12,20,'2026-11-23',5.00,2350,140,3),(13,25,'2026-11-16',5.00,2280,145,4),(14,26,'2026-11-17',5.20,2080,175,9),(15,28,'2026-11-20',5.50,2400,168,8),(16,29,'2026-11-22',10.00,4750,155,6),(17,30,'2026-11-23',4.50,2100,150,5),(18,35,'2026-11-16',3.00,1920,148,5),(19,36,'2026-11-18',3.50,2240,NULL,6),(20,37,'2026-11-22',5.20,3380,158,7),(52,5,'2026-11-25',1.50,1800,NULL,5),(53,6,'2026-11-29',5.00,1800,NULL,5),(54,38,'2026-11-23',7.00,1800,NULL,5),(55,63,'2026-12-25',6.70,4062,69,3);
/*!40000 ALTER TABLE `completed_workout` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-12 23:34:10
