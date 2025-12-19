from grade_manager import GradeManager
import os

def test_system():
    print("Testing Grade Management System...")
    
    # Setup
    gm = GradeManager()
    test_file = "test_grades.json"
    if os.path.exists(test_file):
        os.remove(test_file)

    # 1. Add Student
    print("1. Adding Student 'Alice'...")
    alice_id = gm.add_student("Alice")
    assert alice_id is not None
    print(f"   -> Success. ID: {alice_id}")

    # 2. Add Scores
    print("2. Adding scores for Alice...")
    gm.update_scores(alice_id, "Math", 95)
    gm.update_scores(alice_id, "History", 88)
    
    alice = gm.find_student(alice_id)
    assert alice.subjects["Math"] == 95
    assert alice.subjects["History"] == 88
    print("   -> Success.")

    # 3. Check Grades
    print("3. Checking grades...")
    avg = alice.calculate_average() # (95+88)/2 = 91.5
    grade = alice.get_grade()       # A
    print(f"   -> Average: {avg}, Grade: {grade}")
    assert avg == 91.5
    assert grade == 'A'
    print("   -> Success.")

    # 4. Save
    print("4. Saving to file...")
    gm.save_to_file(test_file)
    assert os.path.exists(test_file)
    print("   -> Success.")

    # 5. Load
    print("5. Loading from file into new manager...")
    gm2 = GradeManager()
    gm2.load_from_file(test_file)
    loaded_alice = gm2.find_student(alice_id)
    assert loaded_alice is not None
    assert loaded_alice.name == "Alice"
    assert loaded_alice.subjects["Math"] == 95
    print("   -> Success.")

    # 6. Delete
    print("6. Deleting student...")
    gm2.delete_student(alice_id)
    assert gm2.find_student(alice_id) is None
    print("   -> Success.")

    # Cleanup
    if os.path.exists(test_file):
        os.remove(test_file)
    
    print("\nALL TESTS PASSED!")

if __name__ == "__main__":
    test_system()
