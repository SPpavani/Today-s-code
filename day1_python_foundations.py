# Day 1: Python Foundations for Data Science
# Author: SP
# Journey: 15-Day Data Science Learning Challenge
# Context: Demonstrating Python basics with real-world data scenarios

# -------------------------------
# Variables (real-world example)
# -------------------------------
# Imagine tracking monthly revenue for a startup
company_name = "AI Startup"
monthly_revenue_in_lakhs = 12.5   # revenue in lakhs INR
growth_rate = 0.08                # 8% monthly growth

print(f"{company_name} current revenue: ₹{monthly_revenue_in_lakhs} lakhs")
print(f"Expected next month revenue: ₹{monthly_revenue_in_lakhs * (1 + growth_rate):.2f} lakhs")

# -------------------------------
# Lists (real-world example)
# -------------------------------
# Skills required for a Data Science project team
team_skills = ["Python", "SQL", "Azure Data Lake", "Power BI", "Machine Learning"]

print("\nTeam Skills Inventory:")
for skill in team_skills:
    print(f"- {skill}")

# -------------------------------
# Loops (real-world example)
# -------------------------------
# Simulate daily active users count for a week
daily_users = [120, 135, 150, 160, 145, 170, 180]

print("\nDaily Active Users Trend:")
for day, users in enumerate(daily_users, start=1):
    print(f"Day {day}: {users} users")

# -------------------------------
# Functions (real-world example)
# -------------------------------
# Function to calculate compound growth of revenue over n months
def project_revenue(initial_revenue, growth_rate, months):
    """Return projected revenue after given months with compound growth"""
    revenue = initial_revenue
    for _ in range(months):
        revenue *= (1 + growth_rate)
    return revenue

print("\nRevenue Projection Example:")
future_revenue = project_revenue(monthly_revenue_in_lakhs, growth_rate, 6)
print(f"Projected revenue after 6 months: ₹{future_revenue:.2f} lakhs")

# -------------------------------
# End of Day 1 Code
# -------------------------------
print("\nDay 1 complete: Practiced Python basics with real-world Data Science context!")
