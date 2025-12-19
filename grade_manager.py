import json
import os
from student import Student

class GradeManager:
    def __init__(self):
        self.students = []

    def find_student(self, student_id):
        """Helper to find a student object by ID."""
        for student in self.students:
            if student.id == student_id:
                return student
        return None

    def add_student(self, name):
        """Adds a new student to the system."""
        new_student = Student(name)
        self.students.append(new_student)
        return new_student.id

    def update_scores(self, student_id, subject, score):
        """Updates the score for a specific student and subject."""
        student = self.find_student(student_id)
        if student:
            student.add_subject(subject, score)
            return True
        return False

    def delete_student(self, student_id):
        """Removes a student from the system."""
        student = self.find_student(student_id)
        if student:
            self.students.remove(student)
            return True
        return False

    def view_report(self):
        """Returns a list of student report strings/data."""
        # Simple text based report for now, or returns list of students to be formatted by CLI
        return self.students

    def save_to_file(self, filename="grades.json"):
        """Saves all student data to a JSON file."""
        data = [s.to_dict() for s in self.students]
        with open(filename, 'w') as f:
            json.dump(data, f, indent=4)

    def load_from_file(self, filename="grades.json"):
        """Loads student data from a JSON file."""
        if not os.path.exists(filename):
            print(f"No existing data file found at {filename}. Starting fresh.")
            return
            
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                self.students = [Student.from_dict(d) for d in data]
        except (json.JSONDecodeError, IOError) as e:
            print(f"Error loading data: {e}")
