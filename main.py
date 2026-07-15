name = input("Enter your real name, Agent: ")
gadget = input("Enter your favourite gadget, Agent: ")

agent_number = 7
speed_rating = 9.5
mission_count = 12
height_m = 1.65
is_active = True

print("Name:", name, "- type:", type(name))
print("Gadget:", gadget, "- type:", type(gadget))
print("Agent Number:", agent_number, "- type:", type(agent_number))
print("Speed Rating:", speed_rating, "- type:", type(speed_rating))
print("Mission Count:", mission_count, "- type:", type(mission_count))
print("Height (m):", height_m, "- type:", type(height_m))
print("Is Active:", is_active, "- type:", type(is_active))

agent_number_text = str(agent_number)
speed_rating_text = str(speed_rating)
mission_count_text = str(mission_count)
height_m_text = str(height_m)
is_active_text = str(is_active)

print("Agent Number (text):", agent_number_text, "- type:", type(agent_number_text))
print("Speed Rating (text):", speed_rating_text, "- type:", type(speed_rating_text))
print("MissionCount (text):", mission_count_text, "- type:", type(mission_count_text))
print("Height (m) (text):", height_m_text, "- type:", type(height_m_text))
print("Is Active (text):", is_active_text, "- type:", type(is_active_text))

first_three = name[0:3]
print(first_three)
last_three = name[-1:]
print(last_three)