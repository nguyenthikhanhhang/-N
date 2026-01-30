from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse,HttpResponseRedirect
from .models import *
import json
from .forms import *
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.db.models import Q
from random import sample