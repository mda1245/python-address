def split_address(address):
    parts = address.split(",")

    street = ""
    city = ""
    zip_code = ""
    state = ""
    country = ""

    found_zip = False
    previous = ""

    for part in parts:
        part = part.strip()

        if part.isdigit():          
            zip_code = part
            city = previous         
            found_zip = True

        elif part.lower() == "pakistan":
            country = part

        elif part.lower() == "capital":
            state = part

        else:
            if not found_zip:       
                street += part + ", "

        previous = part

    
    if city and street:
        street = street.replace(city + ", ", "")

    if street:
        print("address:", street)

    print("city:", city)
    print("zip:", zip_code)

    if state:
        print("state:", state)

    print("country:", country)


user_address = input("Enter your address: ")
split_address(user_address)

