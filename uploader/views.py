# from django.shortcuts import render
# # Create your views here.
# import pandas as pd
# from .models import Record

# def upload_page(request):
#     message = None
#     error = None

#     if request.method == 'POST':
#         file = request.FILES.get('file')

#         if not file:
#             error = "No file uploaded"

#         elif not file.name.endswith('.csv'):
#             error = "Only CSV files are allowed"

#         else:
#             try:
#                 df = pd.read_csv(file)

#                 # Required columns validation
#                 required_columns = ['name', 'email', 'age']
#                 if not all(col in df.columns for col in required_columns):
#                     error = "CSV must contain name, email, age"

#                 else:
#                     for _, row in df.iterrows():
#                         Record.objects.get_or_create(
#                             email=row['email'],
#                             defaults={
#                                 'name': row['name'],
#                                 'age': row['age']
#                             }
#                         )

#                     message = "File uploaded and processed successfully!"

#             except Exception as e:
#                 error = f"Error processing file: {str(e)}"

#     records = Record.objects.all().order_by('-created_at')

#     return render(request, 'upload.html', {
#         'records': records,
#         'message': message,
#         'error': error
#     })

##Seconf file 
# from django.shortcuts import render
# import pandas as pd
# from .models import Record


# def upload_page(request):
#     message = None
#     error = None
#     processed_count = 0
#     skipped_count = 0

#     if request.method == 'POST':
#         file = request.FILES.get('file')

#         # ✅ File validation
#         if not file:
#             error = "No file uploaded"

#         elif not file.name.endswith('.csv'):
#             error = "Only CSV files are allowed"

#         else:
#             try:
#                 # ✅ Read CSV safely
#                 df = pd.read_csv(file, on_bad_lines='skip')

#                 # ✅ Required columns
#                 required_columns = ['name', 'email', 'age']
#                 if not all(col in df.columns for col in required_columns):
#                     error = "CSV must contain name, email, age"

#                 else:
#                     for _, row in df.iterrows():

#                         # ✅ Row validation
#                         if (
#                             pd.isna(row.get('name')) or
#                             pd.isna(row.get('email')) or
#                             pd.isna(row.get('age'))
#                         ):
#                             skipped_count += 1
#                             continue

#                         try:
#                             # ✅ UPSERT (fix your main problem)
#                             Record.objects.update_or_create(
#                                 email=row['email'],
#                                 defaults={
#                                     'name': str(row['name']).strip(),
#                                     'age': int(row['age'])
#                                 }
#                             )
#                             processed_count += 1

#                         except Exception:
#                             skipped_count += 1

#                     message = f"✅ Processed: {processed_count}, Skipped: {skipped_count}"

#             except Exception as e:
#                 error = f"Error processing file: {str(e)}"

#     records = Record.objects.all().order_by('-created_at')

#     return render(request, 'upload.html', {
#         'records': records,
#         'message': message,
#         'error': error
#     })
from django.shortcuts import render
import pandas as pd
from .models import Record
from django.core.paginator import Paginator


def upload_page(request):
    message = None
    error = None
    processed_count = 0
    skipped_count = 0

    # 📤 FILE UPLOAD LOGIC
    if request.method == 'POST':
        file = request.FILES.get('file')

        if not file:
            error = "No file uploaded"

        elif not file.name.endswith('.csv'):
            error = "Only CSV files are allowed"

        else:
            try:
                df = pd.read_csv(file, on_bad_lines='skip')

                required_columns = ['name', 'email', 'age']
                if not all(col in df.columns for col in required_columns):
                    error = "CSV must contain name, email, age"

                else:
                    for _, row in df.iterrows():

                        if (
                            pd.isna(row.get('name')) or
                            pd.isna(row.get('email')) or
                            pd.isna(row.get('age'))
                        ):
                            skipped_count += 1
                            continue

                        try:
                            Record.objects.update_or_create(
                                email=row['email'],
                                defaults={
                                    'name': str(row['name']).strip(),
                                    'age': int(row['age'])
                                }
                            )
                            processed_count += 1

                        except Exception:
                            skipped_count += 1

                    message = f"✅ Processed: {processed_count}, Skipped: {skipped_count}"

            except Exception as e:
                error = f"Error processing file: {str(e)}"

    # 🔍 SEARCH + FILTER
    search_query = request.GET.get('search', '')
    age_filter = request.GET.get('age', '')

    records = Record.objects.all()

    if search_query:
        records = records.filter(
            name__icontains=search_query
        ) | records.filter(
            email__icontains=search_query
        )

    if age_filter:
        records = records.filter(age=age_filter)

    records = records.order_by('-created_at')

    # 📄 PAGINATION
    paginator = Paginator(records, 5)  # 5 records per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'upload.html', {
        'records': page_obj,   # IMPORTANT
        'page_obj': page_obj,
        'message': message,
        'error': error,
        'search_query': search_query,
        'age_filter': age_filter
    })