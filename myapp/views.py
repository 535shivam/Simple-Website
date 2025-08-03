from django.http import HttpResponse , HttpResponseRedirect
from django.shortcuts import render
from .forms import userForm

def simplePage(request):
    return render(request,'homePage.html')

def thankPage(request):
    fn = userForm()
    data = {'form':fn}
    ans = 0
    res = 0
    try:
        # using GET Method 
        # First Method using GET
        # n1 = int(request.GET['num1'])
        # n2 = int(request.GET['num2'])

        # Second method using GET
        # n1 = int(request.GET.get('num1'))
        # n2 = int(request.GET.get('num2'))
        # ans = n1 + n2

        # using POST Method
        if request.method == 'POST':
            number1 = int(request.POST.get('num1'))
            number2 = int(request.POST.get('num2'))
            res = number1 + number2
            data = {
                'number1':number1,
                'number2':number2,
                'output':res,
                'form':fn
            }

    except:
        pass
    #return render(request,'thank.html',{'output':ans})  # this for GET method
    return render(request,'thank.html',data)  # this for POST method

def calculatorPage(request):
    total = ''
    checkP = ''
    
    try:
        if request.method == 'POST':
            if 'calculatorID' in request.POST:
                n1 = eval(request.POST.get('num1'))
                n2 = eval(request.POST.get('num2'))
                oper = request.POST.get('operator')
                if oper == '+':
                    total = n1 + n2
                elif oper == '-':
                    total = n1 - n2
                elif oper == '*':
                    total = n1 * n2
                elif oper == '/':
                    total = n1 / n2
                else:
                    total = 'Invalid Operation'

            elif 'primeID' in request.POST:
                # for validation purpose only
                if request.POST.get('numPrime') == '':
                    return render(request,'calculator.html',{'error': True})
                
                number = eval(request.POST.get('numPrime'))
                if number % 2 == 0:
                    checkP = 'This is prime number.'
                else:
                    checkP = 'This is not prime number.'


    except:
        pass


    data = {
        'total':total,
        'checkP':checkP
    }


    return render(request,'calculator.html',data)


def marksheetCreation(request):

    data = {}    
    if request.method == 'POST':
        s1 = int(request.POST.get('sub1'))
        s2 = int(request.POST.get('sub2'))
        s3 = int(request.POST.get('sub3'))
        s4 = int(request.POST.get('sub4'))
        s5 = int(request.POST.get('sub5'))
        sum = s1 + s2 + s3 + s4 + s5
        per = (sum * 100) / 500
        if per > 75:
            div = 'First Division'
        elif per > 65:
            div = 'Second Division'
        elif per > 50:
            div = 'Third Division'
        else:
            div = 'Fail'

        data = {
            'sum' : sum ,
            'per' : per ,
            'div' : div
        }


    return render(request,'mark.html',data)