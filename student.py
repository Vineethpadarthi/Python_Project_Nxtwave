import uuid

class Student:
    def __init__(self, name, student_id=None, subjects=None):
        self.name = name
        self.id = student_id if student_id else str(uuid.uuid4())[:8]
        self.subjects = subjects if subjects else {}

    def add_subject(self, subject, score):
        """Adds or updates a subject score."""
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0 and 100")
        self.subjects[subject] = score

    def calculate_average(self):
        """Calculates the average score of all subjects."""
        if not self.subjects:
            return 0.0
        return sum(self.subjects.values()) / len(self.subjects)

    def get_grade(self):
        """Determines the letter grade based on the average score."""
        avg = self.calculate_average()
        if not self.subjects:
            return "N/A"
        
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        else:
            return 'F'

    def to_dict(self):
        """Serializes student data to a dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "subjects": self.subjects
        }

    @classmethod
    def from_dict(cls, data):
        """Creates a Student instance from a dictionary."""
        return cls(
            name=data["name"],
            student_id=data["id"],
            subjects=data.get("subjects", {})
        )
