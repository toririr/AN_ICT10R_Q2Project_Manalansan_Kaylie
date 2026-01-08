from js import document

def operation(event):
    text = document.getElementById("text")
    if text is None:
        return
    text.innerHTML = ""
    
    try:
        English = float(document.getElementById("num1").value)
        Math = float(document.getElementById("num2").value)
        Science = float(document.getElementById("num3").value)
        Social = float(document.getElementById("num4").value)
        ICT = float(document.getElementById("num5").value)
        PE = float(document.getElementById("num6").value)
    except Exception:
        result_elem = document.getElementById("result")
        if result_elem:
            result_elem.innerText = "Please enter valid numbers."
        return

    calculate = (English + Math + Science + Social + ICT + PE) / 6
    result = f"Your General Weighted Average is {calculate:.2f}!"
    text.innerHTML = result


def information(event):
    info_box = document.getElementById("info")
    output = document.getElementById("clubinfo")
    club = document.getElementById("club")

    if info_box is None or output is None or club is None:
        return

    info_box.style.display = "block"

    if club.value == "club1":
        output.innerText = (
            "Royal Debate Society\n\n"
            "Description: A club for students who enjoy public\n" 
            "speaking, critical thinking, and discussing real-world\n"
            "issues with confidence and respect. Members\n"
            "participate in friendly debates and speech workshops.\n\n"
            "Meeting Time: Every Tuesday, 3:30–5:00 PM\n\n"
            "Location:  Room 204 (Speech Hall)\n\n"
            "Advisor: Mr. Roque\n\n"
            "Number of Members: 24\n\n"
            "Category: Academic"
        )
    elif club.value == "club2":
        output.innerText = (
            "Enchanted Arts Club\n\n"
            "Description: A creative space where students express\n" 
            "themselves through painting, crafts, digital art, and\n"
            "design. The club hosts seasonal art exhibits around\n"
            "campus.\n\n"
            "Meeting Time: Every Wednesday, 3:30–5:00 PM\n\n"
            "Location:  Art Studio A\n\n"
            "Advisor: Ms. Aguirre\n\n"
            "Number of Members: 31\n\n"
            "Category: Non-Academic"
        )
    elif club.value == "club3":
        output.innerText = (
            "Crown Readers Circle\n\n"
            "Description: A literary club that encourages reading,\n" 
            "storytelling, poetry writing, and book discussions. \n"
            "Members also host monthly reading events or younger\n"
            "students.\n\n"
            "Meeting Time: Every Monday, 3:30–4:45 PM\n\n"
            "Location:  Library Reading Room\n\n"
            "Advisor: Ms. Franco\n\n"
            "Number of Members: 18\n\n"
            "Category: Academic"
        )
    elif club.value == "club4":
        output.innerText = (
            "Golden Steps Dance Crew\n\n"
            "Description: A performance club dedicated to dance\n" 
            "training, stage confidence, and choreography for school\n"
            "programs and competitions.\n\n"
            "Meeting Time: Every Thursday & Saturday, 4:00–6:00 PM\n\n"
            "Location:  School Gym\n\n"
            "Advisor: Mr. Alegrid\n\n"
            "Number of Members: 22\n\n"
            "Category: Non-Academic"
        )
    else:
        output.innerText = "Please select a club."
