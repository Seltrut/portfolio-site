import json
from django.http import HttpResponse
from django.template import loader
from django.contrib.auth.models import Group, User
from django.shortcuts import redirect
from rest_framework import permissions, viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Item, UploadedImage, UserDetails, Horoscope, LegoBrick, Ornament, Contact
from .forms import UploadImageForm, AstroForm, ContactForm
from .services import MosaicMakerService
from .serializers import GroupSerializer, UserSerializer, HoroscopeSerializer, OrnamentSerializer
from .helpers import AstroHelper, ImageDisplayHelper
from datetime import date
import cv2

#Storefront inventory
def inventory(request):
    '''
    Returns an HTTP Response containing the storefront listing 
    all of the currently available items for sale
    '''
    inventory = Item.objects.all().values()
    template = loader.get_template('inventory.html')
    context = {
        'inventory': inventory
    }
    return HttpResponse(template.render(context, request))

#Storefront individual listing
def listing(request, slug):
    '''
    Returns an HTTP Response with the details for an item that is for sale
    (does not exist yet)
    '''
    item = Item.objects.get(slug=slug)
    #item_details.html does not exist yet
    template = loader.get_template('item_details.html')
    context = {
        'item': item,
    }
    return HttpResponse(template.render(context, request))

def landing(request):
    '''
    Returns an HTTP Response containing the landing page for the site
    '''
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = Contact(name=form.cleaned_data['name'], email=form.cleaned_data['email'], organization=form.cleaned_data['organization'], message=form.cleaned_data['message'])
            print(contact)
            contact.save()
            return redirect('contact_thankyou')
        else:
            return HttpResponse('Bad')
    else:
        template = loader.get_template('landing.html')
        form = ContactForm()
        context = {
            'authenticated': request.user.is_authenticated,
            'form': form
        }
        return HttpResponse(template.render(context, request))
    
def contact_thankyou(request):
    '''
    Returns an HTTP Response containing a thank you for people who have filled out the contact form on the landing page
    '''
    template = loader.get_template('thank_you.html')
    context = {}
    return HttpResponse(template.render(context, request))
    pass

#Testing for portfolio site
def upload_image(request):
    '''
    Returns an HTTP Response that allows the user to upload an image.
    If the user has uploaded an image returns the instructions for 
    creating a brick mosaic out of the image.
    '''
    if request.method == 'POST':
        mos_maker_service = MosaicMakerService()
        uploaded_image = request.FILES['image']
        pieces_dict, mosaic = mos_maker_service.create_mosaic_from_image(uploaded_image)
        piece_data = {}
        for piece in pieces_dict.keys():
            piece_data[piece] = {
                'amount': pieces_dict[piece],
                'color': LegoBrick.objects.get(lego_id=piece).hex_cd,
            }

        display_helper = ImageDisplayHelper()
        
        mosaic_panels = [[display_helper.numpy_to_uri(cv2.cvtColor(mosaic[x][y].image, cv2.COLOR_BGR2RGB) ) for x in range(len(mosaic))] for y in range(len(mosaic[0]))]
        color_data = [[get_panel_data(mosaic[x][y]) for x in range(len(mosaic))] for y in range(len(mosaic[0]))]
        template = loader.get_template('mosaic_render.html')
        context = {
            'panels': mosaic_panels,
            'color_data': color_data,
            'pieces' : piece_data,
            'pieces_json' : json.dumps(piece_data),
            'filename': uploaded_image.name.split('.')[0],
            'num_cols': len(mosaic_panels)
        }
        return HttpResponse(template.render(context, request))
    else:
        form = UploadImageForm()
        template = loader.get_template('upload_image.html')
        context = {
            'form': form,
        }
        return HttpResponse(template.render(context, request))

def astro(request):
    '''
    Returns an HTTP Response containing horoscope data.
    Defaults to the user's horoscope if the user is logged in,
    otherwise returns the horoscope for the zodaic that encompasses 
    today's date.
    '''
    astro_helper = AstroHelper()
    zodiac_date = UserDetails.objects.get(user=request.user).date_of_birth if request.user.is_authenticated else date.today()
    zodiac_sign = astro_helper.find_zodiac_sign(zodiac_date.day, zodiac_date.month)
    print(zodiac_sign)
    form = AstroForm(initial = {'select_your_sign' : Horoscope.objects.get(sign=zodiac_sign)})

    horoscope_data = dict()
    vibes = dict()
    for entry in Horoscope.objects.all():
        horoscope_data[entry.sign] = entry.horoscope
        vibes[entry.sign] = entry.vibe

    template = loader.get_template('horoscope.html')
    context = {
        'form': form,
        'data': horoscope_data,
        'vibes': vibes,
    }
    
    return HttpResponse(template.render(context, request))

def get_panel_data(panel): 
    '''
    Helper method for creating a matrix of hex codes from the given panel
    '''
    panel_data =[[panel.pieces[x][y].hex_cd for x in range(len(panel.pieces))] for y in range(len(panel.pieces[0]))]
    return panel_data

class UserViewSet(viewsets.ModelViewSet):
    '''
    API endpoint that allows users to be viewed or edited
    '''
    queryset = User.objects.all().order_by('-date_joined')
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

class GroupViewSet(viewsets.ModelViewSet):
    '''
    API endpoint that allows groups to be viewed or edited
    '''
    queryset = Group.objects.all().order_by('name')
    serializer_class = GroupSerializer
    permission_classes = [permissions.IsAuthenticated]

@api_view(['GET', 'POST'])
def ornament_list(request, username):
    '''
    View all ornaments or create a new ornament
    '''
#def ornament_list(request):
    #user = request.user
    ## TODO: create login api and use the current user instead of passing a username
    # user = request.user
    user = User.objects.get(username=username)
    if request.method == 'GET':
        ornaments = Ornament.objects.filter(user=user)
        serializer = OrnamentSerializer(ornaments, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = OrnamentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def ornament_details(request, id):
    '''
    View, update, and delete data for an individual ornament
    '''
    user = request.user
    try:
        ornament = Ornament.objects.get(ornament_id=id, user=user)
    except Ornament.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = OrnamentSerializer(ornament, data=request.data)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = OrnamentSerializer(ornament, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        ornament.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
@api_view(['GET'])
def horoscope_list(request):
    '''
    List all horoscopes
    '''
    if request.method == 'GET':
        horoscopes = Horoscope.objects.all()
        serializer = HoroscopeSerializer(horoscopes, many=True)
        return Response(serializer.data)
    
@api_view(['GET', 'PUT', 'DELETE'])
def horoscope_details(request, sign):
    '''
    View, update, and delete data for an individual horoscope
    '''
    try:
        horoscope = Horoscope.objects.filter(sign=sign.capitalize()).first()
    except Horoscope.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = HoroscopeSerializer(horoscope)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = HoroscopeSerializer(horoscope, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        horoscope.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)