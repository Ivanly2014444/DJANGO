from django import forms
from catalog.models import Product

FORBIDDEN_WORDS = (
    "казино",
    "криптовалюта",
    "крипта",
    "биржа",
    "дешево",
    "бесплатно",
    "обман",
    "полиция",
    "радар",
)

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ("name", "overview", "img", "category", "price_per_item",'is_active')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs["class"] = "form-control"
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs["class"] = "form-check-input"


    def clean_price_per_item(self):
        price = self.cleaned_data.get("price_per_item")
        if price is not None and price < 0:
            raise forms.ValidationError(f"Цена должна быть отрицательной, при этом ваша цена = {price}")
        return price

    def clean_name(self):
        name = self.cleaned_data.get("name")
        if name is None:
            raise forms.ValidationError("Поле нельзя оставить пустым")
        else:
            for word in FORBIDDEN_WORDS:
                if word in name.lower():
                    raise forms.ValidationError(f"Неподходящее слово: {word}")
        return name

    def clean_overview(self):
        overview = self.cleaned_data.get("overview")
        if overview is None:
            raise forms.ValidationError("Поле нельзя оставить пустым")
        else:
            for word in FORBIDDEN_WORDS:
                if word in overview.lower():
                    raise forms.ValidationError(f"Неподходящее слово: {word}")
        return overview