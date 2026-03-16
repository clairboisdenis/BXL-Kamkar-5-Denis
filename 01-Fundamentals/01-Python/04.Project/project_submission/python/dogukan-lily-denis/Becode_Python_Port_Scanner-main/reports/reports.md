### IN THIS FOLDER YOU CAN FIND .JSON FILES WITH THE RESULTS

Line 9 : threadpoolexecuter : is that the workers/concurrency ? 

This comes from the concurrent.futures module. We import ThreadPoolExecutor to handle multithreading in a more structured way.
While we could create basic threads just to open and close connections, ThreadPoolExecutor makes it easier to manage concurrency and perform more complex threading tasks.

Line 47, 70: def scan_port ... we don't define self. deviates from the lecture/learning 

We don’t define self here because scan_port is just a simple function and not a method inside a class.
Since we are not using object-oriented programming (OOP) in this case, self is not required.

Line 50 : we haven't studied s as a variable, should we annotate? 

I think I didn't really understood your question but you can choose what to name it after the "as" in line 50. annotate what do you mean by that?

Line 132 : filtered = timeout but its hard to see in this line equation. Not sure anything needs to change (properly annotated above to explain), but somehow feels like something is missing. Maybe I should study debug command better. Maybe its because it says "unexpected response"... we know what the response is (re: timeout)? 

in this case if the function cannot return "filterer", "open" or "closed" before the end of the function it will automatically return "filtered" to avoid having no return. theorecelly the function should return something before arriving here but if something we didn't calculate during the operation happen it will return that and in the debug we put unexpected response cause we don't really know the cause it can be anything

Line 214 : "with lock"... don't understand. I need someone to explain threading locking (I think I vaguely remember this has to do with which worker sequence writes to avoid overwrite ?) 

that's exactly it we use lock to avoid multiple thread writing in the same variable at the same time to avoid overwriting ex: thread1 --> val=0, thread2 --> val=0 if both thread finish at the same it will try to write in val at the same time and instead of having val =2 we will have val=1 because they overwrited each other. idk if this is clear.

Line 223 : only three common ports ? is there a reason why we only picked these three ? for security reasons ? 

if you are talking about the scan in port 22,80,443 it's just bcs they are the most common port open in a server. we could use other or more but it's ressource conssuming. we could also use ICMP ping to detect if the machine is alive but the firewall could block these.

Line 273 : shouldn't this 1,2 be different (the SYN options are 2,4)

tecnilly 1,2 they do the same thing they scan the port of a single ip we are just going to choose wich method to use if he choose 1 we are using classic TCP connection to check if the port is open by calling "scan_ports" and if he choose 2 the use_syn value will be "TRUE" and he will call "syn_scan_ports" and the sale goose for the point 3-4

Line 347 : is this new ? yesterday didn't work 

I mean idk why yesterday ctrl+C didn't work but usually it should always work

Line 359-onwards : I remember from yesterday that Denis didn't get asked how many workers in the individual prompts. Is this fixed? 

we don't use thread for a single ip scan i thing that would be overkill lmao

No questions for Cli.py, or readme.md 
yaay

General questions: 
Why have a TCP scan and a simple SYN scan ? How does this differentiate from the wireshark ARP scan ? 

the TCP scan is going to do a complete scan like that : SYN -> SYN ACK -> ACK we do a complete connection whats nmap and our SYN scan is doing is : SYN -> SYN ACK -> RST . we don't etablish the connection with the server.
and for wireshark i thing you are mistaken it don't do and ARP scan to detect if the port is open.

Why use json instead of the other options like csv or txt ? 

just for readability you can check what a CSV file look like and it's horrible same for txt

Why have three .py scripts ? is this common in coding ? 

yep it's a common practice to separate the code in differents part to make it more readable bcs 600 line of code in a single files it's a nightmare.


overarching questions for report: 
What do these 4 types look like for a defender ? 
why authorization matters beforehand? 
what are our edge cases ? (outside of open, closed ports... any discussion points?) 
"What your Wireshark observations taught you before building ..." Besides SYN/RST floods, did we learn anything important that could influence how we build our code? To be different than the other groups, do we want to fine-tune our code (for ex, to better avoid detection ? reduce common ports that are always closed? target only unsecured ports?) 