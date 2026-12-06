from django.shortcuts import render
from.models import CalculationHistory

def home(request):
    result=None
    history=CalculationHistory.objects.all().order_by("-id")

    if request.method=="POST":
     print("CALCULATE BUTTON CLICKED")  
     try:
       num1=float(request.POST.get('num1'))
       num2=float(request.POST.get('num2'))
       operator=request.POST.get('operator')

       if operator=='+':
            result=num1+num2
       elif operator=='-':
            result=num1-num2
       elif operator=='*':
            result=num1*num2
       elif operator=='/':
            if num2 !=0:
                result=num1/num2
            else:
                result+"cannot divide by zero"

                if isinstance(result, (int, float)):
                    print("SAVING HISTORY NOW")
                    CalculationHistory.object.create(
                        num1=num1,
                        operator=operator,
                        num2=num2,
                        result=str(result))
 
     except (ValueError, TypeError):
       result = "invalid input"

       history=CalculationHistory.objects.all().order_by("-id")
       
       
    return render(request,'calculator/home.html',{'result':result, "history":history})          

                          
                          
                          
                          
                          
                          
                          
                          
                          
                          
                          
                          
                          
                          
                          
                          
                          
                               

    