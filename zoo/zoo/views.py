from django.shortcuts import render
from django.http import JsonResponse
from zoodb.models import animals
from zoodb.models import donar
from zoodb.models import caretaker



def display_landing(request):
    return render(request,"landingpage.html")
tiger={
    'title':'bengal tiger',
    
    'image':"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcToNRDU9KYnAwlNsJvii7njscMkZtXd9i8wkg&s",
    
    'food':'meat',
    'description':"royal bengal tiger",
    "place":"bengal",
    "age":20,
    "donatedby":"xyz",
    "donate":True
    }
lion={
    'title':'lion',
    
    "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSL6i2YDWK4XHYZomKwlRVDLKyoHKF8depqDg&s",
    'food':"deer",
    'description':'king of jungle',
    'place':"gujrat",
    'age':20,
    'donatedby':"abc",
    'donate':False


}
cheetah={
    'title':'cheetah',
         
    "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTgZGKkmgcZBuV_B6WG-iM4Gttqpo5UpJnL1g&s",
    'food':" fresh meat",
    'description':'fastest animal',
    'place':"namibia",
    'age':25,
    "donatedby":"pqr",
    'donate':True

}
monkey={
    'title':'monkey',
    
    "image": "https://media.cntraveler.com/photos/53e2da95dddaa35c30f604ab/master/pass/toque-macaques-sri-lanka-H-Lansdown-Alamy.jpg",
    'food':" banana",
    'description':'monkey',
    'place':"india",
    'age':13,
    "donatedby":"mno",
    'donate':True

}
elephant={
    'title':'elephant',
    
    "image": "https://i.natgeofe.com/k/e7ba8001-23ac-457f-aedb-abd5f2fdda62/moms5_4x3.png",
    'food':" fruits",
    'description':'mammal',
    'place':"africa",
    'age':25,
    "donatedby":"qrs",
    'donate':True

}

giraffe={
    'title':'giraffe',
    'title':'giraffe',
    "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSKl6enqS2jIpPUyvhE6uxU4UOAke-tTNUjZA&s",
    'food':" leaves",
    'description':'longest animal',
    'place':" south africa",
    'age':30,
    "donatedby":"lmn",
    'donate':True

}









def display_tiger(request):
    return render(request,"animal.html",context=tiger)
def display_lion(request):
    return render(request,"animal.html",context=lion)
def display_cheetah(request):
    return render(request,"animal.html",context=cheetah)
def display_monkey(request):
    return render(request,"animal.html",context=monkey)
def display_elephant(request):
    return render(request,"animal.html",context=elephant)
def display_giraffe(request):
    return render(request,"animal.html",context=giraffe)
def animal_data(request):
    animals = [
     {
    'title':'bengal tiger',
    
    'image':"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcToNRDU9KYnAwlNsJvii7njscMkZtXd9i8wkg&s",
    
    'food':'meat',
    'description':"royal bengal tiger",
    "place":"bengal",
    "age":20,
    "donatedby":"xyz",
    "donate":True
    },
    {
    'title':'lion',
    
    "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSL6i2YDWK4XHYZomKwlRVDLKyoHKF8depqDg&s",
    'food':"deer",
    'description':'king of jungle',
    'place':"gujrat",
    'age':20,
    'donatedby':"abc",
    'donate':False,
   },
   {
    'title':'cheetah',
         
    "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTgZGKkmgcZBuV_B6WG-iM4Gttqpo5UpJnL1g&s",
    'food':" fresh meat",
    'description':'fastest animal',
    'place':"namibia",
    'age':25,
    "donatedby":"pqr",
    'donate':True,
},
{
    'title':'monkey',
    
    "image": "https://media.cntraveler.com/photos/53e2da95dddaa35c30f604ab/master/pass/toque-macaques-sri-lanka-H-Lansdown-Alamy.jpg",
    'food':" banana",
    'description':'monkey',
    'place':"india",
    'age':13,
    "donatedby":"mno",
    'donate':True,

},
   {
    'title':'elephant',
    
    "image": "https://i.natgeofe.com/k/e7ba8001-23ac-457f-aedb-abd5f2fdda62/moms5_4x3.png",
    'food':" fruits",
    'description':'mammal',
    'place':"africa",
    'age':25,
    "donatedby":"qrs",
    'donate':True,

}

    ]
    return JsonResponse({'status':200,"data":animals})
def login(request):
    email_value=request.GET.get('email')
    passward_value=request.GET.get('passward')
    print(email_value)
    print(passward_value)
    return JsonResponse({'emai':email_value,'passward':passward_value})
def signup(request):
    name=request.GET.get('name')
    no_of_persons=request.GET.get('no_of_persons')
    email_value=request.GET.get('email_value')
    print(name)

    print(no_of_persons)
    print(email_value)
    return JsonResponse({'name':name,'no_of_persons':no_of_persons,'email_value':email_value})
    
def fetch_animal(request):
# convert QuerySet to list
  #return JsonResponse(data, safe=False)  
  result = animals.objects.all().values('animal_name','age','food','place')
  return render(request, 'model.html', {'animals': result})

def add_animals(request):
  name_value=request.GET.get('name')
  age_value=request.GET.get('age')
  food_value=request.GET.get('food')
  place_value=request.GET.get('place')

  animals.objects.create(
    animal_name=name_value,
    age=age_value,
    food=food_value,
    place=place_value
  )
  return JsonResponse({'message':'animal added'})
def update_animals(request):
    name_value=request.GET.get('name')
    age_value=request.GET.get('age')
    food_value=request.GET.get('food')
    place_value=request.GET.get('place')

    try:
        animal= animals.objects.filter(animal_name=name_value)
        animal.age = age_value
        animal.food = food_value
        animal.place = place_value
    
        animal.update(age=age_value, food=food_value, place=place_value)
        return JsonResponse({'message': 'Event updated successfully'})
    except animals.DoesNotExist:
        return JsonResponse({'error': 'Event not found'})



def fetch_donar(request):
# convert QuerySet to list
  #return JsonResponse(data, safe=False)  
  result = donar.objects.all().values('animal_name','donar_name','age','amount')
  return render(request, 'donar.html', {'donar': result})
  #return JsonResponse(list(result), safe=False)

def add_donar(request):
    # Read exactly the query parameters in your URL
    name = request.GET.get('animalname')       # URL has ?animalname=dog
    Donar_name = request.GET.get('donarname')  # URL has ?donarname=sahana
    age_value = request.GET.get('age')
    amount_value = request.GET.get('amount')

    # Validation: make sure required fields exist
    if not name or not Donar_name:
        return JsonResponse({'error': 'animalname and donarname are required'}, status=400)

    # Create the donar record
    donar.objects.create(
        animal_name=name,
        donar_name=Donar_name,
        age=age_value,
        amount=amount_value
    )

    return JsonResponse({'message': 'animal added'})

def update_donars(request):
    animal_name_value=request.GET.get('animalname')
    donar_name_value=request.GET.get('donarname')
    age_value=request.GET.get('age')
    amount_value=request.GET.get('amount')

    try:
        Donars=donar.objects.filter(animal_name=animal_name_value)
        Donars. donar_name= donar_name_value
        Donars. age= age_value
        Donars.amount = amount_value
    
        Donars.update(donar_name=donar_name_value,age=age_value,amount=amount_value)
        return JsonResponse({'message': 'Event updated successfully'})
    except Donars.DoesNotExist:
        return JsonResponse({'error': 'Event not found'})



def fetch_caretaker(request):
# convert QuerySet to list
  #return JsonResponse(data, safe=False)  
  result = caretaker.objects.all().values('name','animal','experience','salary')
  return render(request, 'caretaker.html', {'caretaker': result})
  #return JsonResponse(list(result), safe=False)



def add_caretaker(request):
    # Read exactly the query parameters in your URL
    caretaker_name = request.GET.get('name')       # URL has ?animalname=dog
    animal_name = request.GET.get('animal')  # URL has ?donarname=sahana
    experience_value = request.GET.get('experience')
    salary_value = request.GET.get('salary')

    # Validation: make sure required fields exist
    '''if not name or not Donar_name:
        return JsonResponse({'error': 'animalname and donarname are required'}, status=400)'''

    # Create the donar record
    caretaker.objects.create(
        name=caretaker_name,
        animal=animal_name,
        experience=experience_value,
        salary=salary_value
    )

    return JsonResponse({'message': 'animal added'})

def update_caretaker(request):
    caretaker_name_value = request.GET.get('caretaker')
    animal_name_value = request.GET.get('animal')
    experience_value = request.GET.get('experience')
    salary_value = request.GET.get('salary')

    # Filter QuerySet
    caretakers = caretaker.objects.filter(name=caretaker_name_value)

    if caretakers.exists():
        # Update all matched records
        caretakers.update(
            animal=animal_name_value,
            experience=experience_value,
            salary=salary_value
        )
        return JsonResponse({'message': 'Caretaker updated successfully'})
    else:
        return JsonResponse({'error': 'Caretaker not found'})
