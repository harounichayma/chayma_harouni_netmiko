from netmiko import ConnectHandler

print("Hello, Git!")

router = {
    "device_type": "cisco_ios",
    "host": "sandbox-ios_xe-latest-1.cisco.com",
    "username": "admin",
    "password": "C1sco12345",
    "secret": "C1sco12345",
    "port": 22,

}

def main():
    print("Connexion au routeur...")
    connection = ConnectHandler(**router)
    connection.enable()

    print("\n=== Date du routeur ===")
    print(connection.send_command("show clock"))

    print("\n=== Interfaces ===")
    

    with open("interfaces.txt", "w") as f:
        f.write(connection.send_command("show ip interface brief"))

    print("Interfaces sauvegardées.")

    config = [
        "interface loopback0",
        "ip address 10.8.8.8 255.255.255.240",
        "no shutdown"
    ]

    print("\n=== Configuration Loopback ===")
    print(connection.send_config_set(config))

    connection.disconnect()
    print("Déconnexion OK.")

if __name__ == "__main__":
    main()