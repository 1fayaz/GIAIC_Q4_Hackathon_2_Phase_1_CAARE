# Console Application Interface Contracts: In-Memory Console-Based Todo Application (Phase I)

## Overview
This document defines the interface contracts for the console-based todo application. Since this is a console application, the "contracts" define the user interaction patterns and expected behaviors.

## Core Operations

### 1. Add Task
**Command Pattern**: Interactive menu selection → User input prompts
**Input**:
- Title (required string)
- Description (optional string)
**Processing**:
- Validate title is not empty
- Generate unique ID
- Set status to "Pending"
- Store in memory
**Output**:
- Success message with assigned ID
- Error message if validation fails

### 2. View Tasks
**Command Pattern**: Interactive menu selection
**Input**: None
**Processing**:
- Check if tasks exist
- Format tasks for display
**Output**:
- List of all tasks with ID, title, status, and description
- Message if no tasks exist

### 3. Update Task
**Command Pattern**: Interactive menu selection → ID input → field updates
**Input**:
- Task ID (integer)
- New title (optional string)
- New description (optional string)
**Processing**:
- Validate task ID exists
- Update specified fields
**Output**:
- Success confirmation
- Error if task ID not found

### 4. Mark Task Complete
**Command Pattern**: Interactive menu selection → ID input
**Input**:
- Task ID (integer)
**Processing**:
- Validate task ID exists
- Verify task is not already completed
- Update status to "Completed"
**Output**:
- Success confirmation
- Error if task ID not found or already completed

### 5. Delete Task
**Command Pattern**: Interactive menu selection → ID input
**Input**:
- Task ID (integer)
**Processing**:
- Validate task ID exists
- Remove task from memory
**Output**:
- Success confirmation
- Error if task ID not found

### 6. Exit Application
**Command Pattern**: Interactive menu selection
**Input**: None
**Processing**:
- Terminate application gracefully
**Output**:
- Application exits without error

## Error Handling Contracts

### Input Validation
- Invalid task IDs: Display "Task not found" message
- Empty titles: Display "Title cannot be empty" message
- Invalid menu selections: Display "Invalid option" and show menu again

### Expected Error Messages
- "Task with ID {id} not found"
- "Title cannot be empty"
- "Invalid option, please try again"
- "Task is already completed"