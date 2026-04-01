import socket
import datetime as d
import threading as th

print("A new and improved version that can scan multiple ports and there are two new modes which are single port mode which will require to enter the mode s and multiple port mode which requires you to enter m for mode")

mode = input("Enter mode: ")
try:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    #Single port mode
    if mode == "s":
        target1 = input("Enter target: ")
        port = int(input("Enter port: "))
        begin1 = d.datetime.now()
        print("-"*40)
        print(f"Scanning {target1}.....")
        print(f"Started at {begin1}")
        print("-"*40)
        result = client.connect_ex((target1, port))
        if result == 0:
            print(f"Port {port} is open")

        else:
            print(f"Port {port} is closed")
        
        end1 = d.datetime.now()
        
        total1 = end1 - begin1
        print("-"*40)
        print(f"Finished at {end1}")
        print(f"Total time taken: {total1}")
        print("-"*40)

    #Multi port mode
    elif mode == "m":
        target2 = input("Enter target: ")

        portr1 = int(input("Enter lowest port: "))
        portr2 = int(input("Enter highest port: "))
        begin2 = d.datetime.now()
        print("-"*40)
        print(f"Scanning {target2}.....")
        print(f"Started at {begin2}")
        print("-"*40)
        def scan1(target2, portr1, portr2):
            if portr1 > portr2:
                print("Errror: lowest port cannot be higher than highest port")
            else:
                for mport in range(portr1, portr2 + 1):
                    client2 = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    client2.settimeout(1)
                    result2 = client2.connect_ex((target2, mport))
                    if result2 == 0:
                        print(f"Port {mport} is open")
                    client2.close()
        
        f1mid = int((portr1 + portr2) // 6)
        b1mid = int((portr1 + portr2) // 5)
        bmid = int((portr1 + portr2) // 4)
        fmid = int((portr1 + portr2) // 3)
        mid = int((portr1 + portr2) // 2)
        mid1 = int((portr1 + portr2) // 1.5)
        mid2 = int((portr1 + portr2) // 1.25)
        mid3 = int((portr1 + portr2) // 1.125)
        mid4 = int((portr1 + portr2) // 1.0625)
        mid5 = int((portr1 + portr2) // 1.03125)
        rpt1 = th.Thread(target=scan1, args=(target2, portr1 - 1, mid))
        rpt2 = th.Thread(target=scan1, args=(target2, f1mid, b1mid,))
        rpt3 = th.Thread(target=scan1, args=(target2, bmid, fmid,))
        rpt4 = th.Thread(target=scan1, args=(target2, fmid, mid,))
        rpt5 = th.Thread(target=scan1, args=(target2, mid, mid1,))
        rpt6 = th.Thread(target=scan1, args=(target2, mid2, mid3,))
        rpt7 = th.Thread(target=scan1, args=(target2, mid4, mid5,))
        rpt8 = th.Thread(target=scan1, args=(target2, mid5, portr2 + 1,))

        rpt1.start()
        rpt2.start()
        rpt3.start()
        rpt4.start()
        rpt5.start()
        rpt6.start()
        rpt7.start()
        rpt8.start()

        
        rpt1.join()
        rpt2.join()
        rpt3.join()
        rpt4.join()
        rpt5.join()
        rpt6.join()
        rpt7.join()
        rpt8.join()

        end2 = d.datetime.now()
        total2 = end2 - begin2
        print("-"*40)
        print(f"Finished at {end2}")
        print(f"Total time taken: {total2}s")
        print("-"*40)

except Exception as e:
    print(f"Error: {e}")
