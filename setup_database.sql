-- LMS Database Setup Script
-- This script creates the LMS database and imports the schema

-- Create database if it doesn't exist
CREATE DATABASE IF NOT EXISTS lms;
USE lms;

-- Import the main schema from lms.sql
-- You can run this file in MySQL Workbench or command line:
-- mysql -u root -P 3307 -p lms < setup_database.sql

-- After running this, you'll need to:
-- 1. Update PHP files to use port 3307
-- 2. Set the correct MySQL password in PHP connection strings
-- 3. Start the PHP development server

