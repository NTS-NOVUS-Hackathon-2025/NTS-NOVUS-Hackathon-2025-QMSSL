print("WElcome To SAFENEST")
L1,L2,L3,L4,L5,L6,L7=[],[],[],[],[],[],[]
j,k,l,m,n=0,0,0,0,0
def access(r):
    for s in r:
        print(s)
while True:
    print("1-ANONYMOUS INCIDENT REPORTING")
    print("2-MENTAL HEALTH BOT")
    print("3-ADMIN DASHBOARD")
    a=int(input("What do you want to do:"))
    match a:
        case 1:
            b=input("Do you want to report anonymously")
            b=b.upper()
            match b:
                case "YES":
                    c=int(input("What do you want to report 1-BULLYING, 2-THREAT, 3-ABUSE, 4-CYBER ISSUE, 5-OTHERS"))
                    match c:
                        case 1:
                            d=input("Enter your problem")
                            L1.append(d)
                            j+=1
                            print("Your problem has been sent to admin")
                        case 2:
                            e=input("Enter your problem")
                            L2.append(e)
                            k+=1
                            print("Your problem has been sent to admin")
                        case 3:
                            f=input("Enter your problem")
                            L3.append(f)
                            l+=1
                            print("Your problem has been sent to admin")
                        case 4:
                            g=input("Enter your problem")
                            L4.append(g)
                            m+=1
                            print("Your problem has been sent to admin")
                        case 5:
                            h=input("Enter your problem")
                            L5.append(h)
                            n+=1
                            print("Your problem has been sent to admin")
                        case default:
                            print("Invalid choice")
                case "NO":
                    c=int(input("What do you want to report 1-BULLYING, 2-THREAT, 3-ABUSE, 4-CYBER ISSUE, 5-OTHERS"))
                    match c:
                        case 1:
                            d=input("Enter your problem with name and class")
                            L1.append(d)
                            j+=1
                            print("Your problem has been sent to admin")
                        case 2:
                            e=input("Enter your problem with name and class")
                            L2.append(e)
                            k+=1
                            print("Your problem has been sent to admin")
                        case 3:
                            f=input("Enter your problem with name and class")
                            L3.append(f)
                            l+=1
                            print("Your problem has been sent to admin")
                        case 4:
                            g=input("Enter your problem with name and class")
                            L4.append(g)
                            m+=1
                            print("Your problem has been sent to admin")
                        case 5:
                            h=input("Enter your problem with name and class")
                            L5.append(h)
                            n+=1
                            print("Your problem has been sent to admin")
                        case default:
                            print("Invalid choice")
                case default:
                    print("Invalid choice")
        case 2:
            t=input("Heyy!! I am here to here to help you today. Feel free to share anything. How are you feeling today.")
            t=t.upper()
            v=t.split()
            L=["DEPRESSED","DEPRESSION","ANXIETY","HARM","SUICIDE","ANXIOUS","SCARED","PANICKED","PANICKING","PANIC ATTACK","PANIC","SAD"]
            for u in range(12):
                if L[u] in v:
                    match u:
                        case 1|0:
                            w=input("So sorry to here that you are depressed. Do you want to consult a counselor. YES or NO")
                            w=w.upper()
                            match w:
                                case "YES":
                                    x=input("In order to consult a councellor please enter your details. It wil be given to the admin and they will soon contact you")
                                    L6.append(x)
                                case "NO":
                                    print("No worries. If you do not want to consult a consellor then talk to an elder or someone who makes you feel comfortable")
                                case default:
                                    print("Invalid choice")
                        case 2|6|5:
                            print("I'm really sorry you're feeling that way. It’s completely normal to feel anxious at times, and I'm here for you.Sometimes, just taking a few deep breaths can help calm things down.")
                        case 3|4:
                            print("I’m so sorry you're feeling this way, but I’m really glad you reached out. You don't have to go through this alone. Please talk to someone who can help—whether it’s a loved one, a counselor, or a helpline.")
                            y=input("Please enter your name and class.")
                            L7.append(y)
                            print("Your report has been sent to the admin they will soon consult you")
                        case 7|8|9|10:
                            print("Take deep breaths and try to ground yourself. Try using positive affirmations like 'I am strong' and seek immediate help from the people nearby")
                        case default:
                            print("I am so sorry to hear that. You should talk about it more so that you can feel")
                        
                                
        case 3:
            while True:
                o=int(input("1-Incident Frequescy, 2-Mental Health Risks, 3-report, 4- EXIT"))
                match o:
                    case 1:
                        print("Incident frquencies")
                        print("Bullying",j)
                        print("Threats",k)
                        print("Abuse",l)
                        print("Cyber Issues",m)
                        print("Others",n)
                    case 2:
                        print("Students at risk self harm/suicide. Please consult them immediately")
                        access(L7)
                        print("Students who want to consult you")
                        access(L6)
                    case 3:
                        while True:
                            p=int(input("1-BULLYING, 2-THREAT, 3-ABUSE, 4-CYBER ISSUE, 5-OTHERS, 6-EXIT"))
                            match p:
                                case 1:
                                    print("Bullying reports")
                                    access(L1)
                                case 2:
                                    print("Threat reports")
                                    access(L2)
                                case 3:
                                    print("Abuse reports")
                                    access(L3)
                                case 4:
                                    print("Cyber issues ")
                                    access(L4)
                                case 5:
                                    print("Other reports")
                                    access(L5)
                                case 6:
                                    break
                                case default:
                                    print("Invalid input")
                    case 4:
                        break
                    case default:
                        print("Invalid input")
                        
                                    
                              
        case default:
            print("Invalid choice")
        
                    
