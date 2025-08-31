import os

def gather_range():
    print("Please provide the ip range you would like to scan")      #gathers range
    octet1 = input("X.o.o.o ") + "."
    octet2 = input("x.X.o.o ") + "."
    octet3 = input("x.x.X.o ") + "."
    octet4 = input("x.x.x.X ")

    print(f"Target IP: {octet1}{octet2}{octet3}{octet4}")

    return f"{octet1}.{octet2}.{octet3}.{octet4}"     #assemble octets into ip & return the object value to the global script

def scan(ip_range):
    #placeholder
    scanCMD = f"nmap {ip_range}"
    os.system(scanCMD)

def main():
    ip_range = gather_range()   #captures the return value
    scan(ip_range)              #for use in here

if __name__ == "__main__":
    main()