
from django .http import HttpResponse
from django .shortcuts import render

def index(request):
    # param = {"name" : "Tejas" , "place" : "Satara"}

    return render (request, "index.html")
    # return HttpResponse("""
    #     <html>
    #         <body>
    #             <h1>Hello Tejas bhai</h1>

    #             <button onclick="window.location.href='/removepunc'">
    #                 Go to RemovePunc
    #             </button>
    #             <button onclick="window.location.href='/capitalizefirst'">
    #                 Go to Capitalize
    #             </button>
                        
    #             <button onclick="window.location.href='/newlineremove'">
    #                 Go to newlineremove
    #             </button>
                        
    #             <button onclick="window.location.href='/spaceremover'">
    #                 Go to spaceremover
    #             </button>
                        
    #         </body>
    #     </html>
    # """)




def removepunc(request):
    # djtext = analyze
    djtext = request.POST.get('text', 'default')
    removepunc = request.POST.get('removepunc', 'off')
    capitalize = request.POST.get('capitalize' , 'off')
    newlineremove = request.POST.get("newlineremove" , "off")
    extraspaceremove = request.POST.get("extraspaceremove" , "off")
    charcount = request.POST.get("charcount" , "off")
    

    punc = '''!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'''
    ct = 0
    if removepunc == "on":
        analyze = ""
        for car in djtext:
            if car not in punc:
                analyze += car
                
        params = {"purpose": "Remove Punctuations" , "Analyzed_text": analyze }
        djtext = analyze

    if capitalize == "on":
        analyze = ""
        for char in djtext:

            analyze = analyze + char.upper()
        params = {"purpose": "Capitalize Text" , "Analyzed_text": analyze }
        djtext = analyze
    
    if (newlineremove == "on"):
        analyze = ""
        for char in djtext:
            if char != "\n" and char != "\r":
                analyze = analyze + char
            else:
                print("no")
                
        params = {"purpose": "Capitalize Text" , "Analyzed_text": analyze }
        djtext = analyze


    if (extraspaceremove == "on"):
        analyze = ""
        for index, char in enumerate(djtext):
            if not(djtext[index] == " " and djtext[index+1] == " "):
                analyze = analyze + char
        params = {"purpose": "Capitalize Text" , "Analyzed_text": analyze }
        djtext = analyze

    if (charcount == "on"):
        analyze = ""
        for char in (djtext):
            ct = ct + 1
        analyze = str(ct)      
        params = {"purpose": "Capitalize Text" ,"count_text": "Count of your text is " , "Analyzed_text": analyze }
        djtext = analyze

    if not (removepunc == "on" or capitalize == "on" or newlineremove == "on" or extraspaceremove == "on" or charcount == "on"):
        return HttpResponse("Please select at least one operation.")

    return render(request, 'analyze.html' , params)




def capitalizefirst(request):
    return HttpResponse("Capitalize First")



def newlineremove(request):
    return HttpResponse("New line remove")



def spaceremove(request):
    return HttpResponse("Space  remover")




