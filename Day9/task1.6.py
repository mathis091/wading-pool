def ship(*fullname, **kwargs):
    print(" ".join(fullname))
    for key, value in kwargs.items():
        print(f"{key}: {value}")

ship("Superman", "The man of steel", apartment="3D", num= 344, street="Clinton Street",
city="Metropolis")