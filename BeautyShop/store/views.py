from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm
from django.http import HttpResponse

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart

    def add(self, product, quantity=1):
        pid = str(product.id)
        if pid not in self.cart:
            self.cart[pid] = {'quantity': 0, 'price': str(product.price), 'name': product.name}
        self.cart[pid]['quantity'] += quantity
        self.session.modified = True

    def remove(self, product):
        pid = str(product.id)
        if pid in self.cart:
            del self.cart[pid]
            self.session.modified = True


def home(request):
    return HttpResponse("Site Django déployé avec succès 🎉")

# return render(request, 'home.html', {'produits': produits})

def dashboard(request):
    produits = Product.objects.all()
    return render(request, 'dashboard.html', {'produits': produits})

def ajouter_produit(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProductForm()
    return render(request, 'ajouter.html', {'form': form})

def modifier_produit(request, id):
    produit = get_object_or_404(Product, id=id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=produit)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProductForm(instance=produit)
    return render(request, 'ajouter.html', {'form': form, 'produit': produit})

def supprimer_produit(request, id):
    produit = get_object_or_404(Product, id=id)
    produit.delete()
    return redirect('dashboard')

def add_to_cart(request, id):
    produit = get_object_or_404(Product, id=id)
    cart = Cart(request)
    cart.add(produit, quantity=1)
    return redirect('home')

def view_cart(request):
    cart = request.session.get('cart', {})
    return render(request, 'cart.html', {'cart': cart})
