def analyze_prereq(query, docs):
    query = query.upper()

    # extract completed courses from query
    completed = []
    if "CS101" in query:
        completed.append("CS101")
    if "CS102" in query:
        completed.append("CS102")
    if "CS201" in query:
        completed.append("CS201")

    # simple catalog logic
    prereq_map = {
        "CS102": "CS101",
        "CS201": "CS102",
        "CS202": "CS102",
        "CS301": "CS201",
        "CS302": "CS201",
        "CS303": "CS201",
        "CS304": "CS202",
        "CS305": "CS202"
    }

    # find target course
    target = None
    for course in prereq_map:
        if course in query:
            target = course
            break

    if not target:
        return "I don't know based on catalog."

    required = prereq_map[target]

    if required in completed:
        return f"Eligible. Prerequisite {required} satisfied."
    else:
        return f"Not eligible. {target} requires {required}."


# -------------------------------
# COURSE PLANNER
# -------------------------------

def generate_plan(completed_courses, catalog):
    plan = []
    reasons = []

    for course, prereq in catalog.items():
        if course not in completed_courses:
            if prereq is None or prereq in completed_courses:
                plan.append(course)
                if prereq:
                    reasons.append(f"{course} (prereq satisfied: {prereq})")
                else:
                    reasons.append(f"{course} (no prereq)")

    # limit to 3 courses
    plan = plan[:3]
    reasons = reasons[:3]

    return plan, reasons


def format_plan(plan, reasons):
    output = "Course Plan:\n"
    for r in reasons:
        output += f"- {r}\n"

    output += "\nWhy:\n"
    output += "- All prerequisites satisfied\n"
    output += "- Fits program structure\n"

    output += "\nRisks:\n"
    output += "- Course availability not in catalog\n"

    return output