import logging
logger = logging.getLogger(__name__)
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

from MachineApp.services.email_service import QuoteEmailService
from .models import Quote, Video

# Create your views here.


def home(request):
    query_set = Video.objects.all().order_by('-created_at')
    return render(request, 'home.html', {"query_set":query_set})


def product(request):
    return render(request, 'product.html')

def Application(request):
    return render(request, 'application.html')

def About(request):
    return render(request, 'about.html')

def Feedback(request):
    return render(request, 'feedback.html')

def Blog(request):
    return render(request, 'blog.html')

def Contact(request):
    return render(request, 'contact.html')

def Story(request):
    return render(request, 'stories.html')

def QuoteMessage(request):
    if request.method == 'POST':

        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        country = request.POST.get('country')
        message = request.POST.get('message')

        # Proper validation
        if not all([name, phone, email, country, message]):
            return JsonResponse({
                "status": "error",
                "message": "All fields are required"
            }, status=400)

        try:
            quote = Quote.objects.create(
                name=name,
                phone=phone,
                email=email,
                country=country,
                message=message
            )

             # ✅ SEND EMAIL (ADD THIS ONLY)
            QuoteEmailService.send_quote_email(
                name=name,
                phone=phone,
                email=email,
                country=country,
                message=message
            )

            return JsonResponse({
                "status": "success",
                "message": "Quote submitted successfully",
                "data": {
                    "id": quote.id,
                    "name": quote.name,
                    "email": quote.email
                }
            }, status=201)

        except Exception as e:
            return JsonResponse({
                "status": "error",
                "message": "Internal server error",
                "error": str(e)
            }, status=500)

    return JsonResponse({
        "status": "error",
        "message": "Invalid request method"
    }, status=405)


def ag_nova_si400(request):
    return render(request, "machines/ag_nova_si400.html")




# views.py

from django.shortcuts import render
from django.http import Http404


PRODUCTS = {
    'tf130': {
        'name': 'AG Class TF130 Fixed Spindle Shaper',
        'model': 'AG CLASS TF130',
        'category': 'Fixed Spindle Shaper',
        'badge': 'FIXED SPINDLE SHAPER',
        'image': 'images/baby1.jpeg',

        'description': (
            'The AG Class TF 130 is a powerful and precise fixed spindle shaper, '
            'built for professionals who demand accuracy, durability, and versatility '
            'in their woodworking operations. Equipped with an 11 HP, 3-phase motor '
            '(220V), it delivers exceptional performance across five spindle speeds '
            'ranging from 3,000 to 10,000 RPM, ensuring optimal results for a variety '
            'of shaping applications. The spacious 47.19” x 28.69” worktable provides '
            'a stable foundation, while the manually adjustable spindle, complete '
            'with a mechanical readout, allows for precise height control. The spindle '
            'fence features mechanical adjustments with memory pins for repeatable '
            'positioning, along with easy front-access handwheel controls for seamless '
            'operation. Designed to accommodate tools up to 250mm in diameter, the '
            'TF 130 also includes reverse spindle rotation for added flexibility. '
            'With its rugged construction, intuitive adjustments, and high-end '
            'features, this shaper is the perfect solution for workshops seeking '
            'efficiency, precision, and long-term reliability.'
        ),

        'accessory_note': (
            'Cast-iron table extensions available as an accessory.'
        ),

        'specification_groups': [
            {
                'title': 'Motor and Worktable',
                'items': [
                    {
                        'label': 'Motor power',
                        'value': '11 HP (8 kW)',
                    },
                    {
                        'label': 'Worktable dimensions',
                        'value': '1200 × 730 mm (47.19" × 28.69")',
                    },
                ],
            },
            {
                'title': 'Spindle and Tooling',
                'items': [
                    {
                        'label': 'Working length of spindle (dia. 1¼")',
                        'value': '180 mm (7")',
                    },
                    {
                        'label': 'Spindle base projection from table with interchangeable spindle',
                        'value': '92 mm (3.56")',
                    },
                    {
                        'label': 'Max. tool diameter retractable under worktable with rings',
                        'value': '320 × 85 mm (12.56" × 3.31")',
                    },
                    {
                        'label': 'Same, with "Fast" section table',
                        'value': '300 × 85 mm (11.75" × 3.31")',
                    },
                ],
            },
            {
                'title': 'Exhaust Outlet Diameters',
                'items': [
                    {
                        'label': 'Spindle hood',
                        'value': '120 mm (4.69")',
                    },
                    {
                        'label': 'Machine base',
                        'value': '120 mm (4.69")',
                    },
                ],
            },
            {
                'title': 'Installation Requirements',
                'items': [
                    {
                        'label': 'Nominal extraction air consumption',
                        'value': '1700 m³/h (986 CFM)',
                    },
                    {
                        'label': 'Air exhaust speed',
                        'value': '20 m/s (66 ft/s)',
                    },
                ],
            },
            {
                'title': 'Electrical Requirements',
                'items': [
                    {
                        'label': 'Power supply',
                        'value': '220 V, 60 Hz, three-phase, 25 A',
                    },
                ],
            },
        ],

        'electrical_note': (
            'Electrical requirements are subject to change and must be verified '
            'before installation.'
        ),

        'standard_equipment': [
            'Manual spindle lifting, complete with mechanical readout of spindle height',
            '5 spindle speeds: 3000 / 4500 / 6000 / 7000 / 10000 rpm',
            'Reverse spindle rotation with electrical interlocking for reverse operation',
            'Spindle fence with mechanical adjustment',
            'Memory pins for accurate and repeatable positioning',
            'Continuous linear adjustment by handwheels accessible from the front of the machine',
            'Maximum tool diameter of 250 mm',
            'Mechanical readout for the adjustments',
            'Adjustment of entire fence (in respect of tool diameter)',
            'Adjustment of infeed fence (thickness to remove)',
        ],

        'tooling_included': [
            'Qty. 1 MK5 1¼” spindle',
            'Toolbox containing wrenches and Allen wrenches',
            'User manual',
            'Spare parts catalog',
        ],

        'safety_protections': [
            'Emergency pushbutton',
            'Safety microswitch on motor access door',
            'Overload switch protection',
            'Auxiliary low voltage circuit (110 volt)',
            'Mechanical brake on main motor',
            'Foot pedal lock',
            '"CSA" rated electrical components, including cables',
            'Main power switch can be locked in the off position with a padlock',
        ],
    },


'industrial-cabinet-saw': {
    'name': 'AGequipment Industrial Cabinet Saw',
    'model': 'ICS32230-TGI321',
    'category': 'Industrial Cabinet Saw',
    'badge': 'INDUSTRIAL CABINET SAW',
    'image': 'images/baby2.jpeg',

    'description': (
        'The AGequipment® Industrial Cabinet Saw is the definition of '
        'industrial grade. The heaviest, most powerful and highest-quality '
        '10-inch cabinet saw available, with peace of mind provided by '
        'AGequipment’s patented safety system. Designed for maximum safety '
        'and performance in industrial and heavy-duty-cycle environments. '
        'The machine features approximately 700 lbs of iron and steel, '
        'advanced dust collection, and a high-performance blade safety system.'
    ),

    'sku': 'ICS32230-TGI321',

    'power': '3PH, 1PH, 230V, 60Hz',

    'fence': '36-inch Industrial T-Glide',

    'specification_groups': [

        {
            'title': 'General Information',
            'items': [
                {
                    'label': 'Machine type',
                    'value': 'Industrial Cabinet Saw',
                },
                {
                    'label': 'Model',
                    'value': 'ICS32230-TGI321',
                },
                {
                    'label': 'SKU',
                    'value': 'ICS32230-TGI321',
                },
                {
                    'label': 'Blade size',
                    'value': '10 inches',
                },
                {
                    'label': 'Machine weight',
                    'value': 'Approximately 700 lbs',
                },
            ],
        },

        {
            'title': 'Electrical Requirements',
            'items': [
                {
                    'label': 'Power supply',
                    'value': '3PH, 1PH, 230V, 60Hz',
                },
            ],
        },

        {
            'title': 'Fence, Rail and Table',
            'items': [
                {
                    'label': 'Fence system',
                    'value': '36-inch Industrial T-Glide',
                },
                {
                    'label': 'Industrial 36-inch rip capacity',
                    'value': '36 inches',
                },
                {
                    'label': 'Industrial 36-inch dimensions',
                    'value': '69 1/4" W × 36 1/2" D × 34" H',
                },
                {
                    'label': 'Industrial 52-inch rip capacity',
                    'value': '52 inches',
                },
                {
                    'label': 'Industrial 52-inch dimensions',
                    'value': '85 1/4" W × 36 1/2" D × 34" H',
                },
            ],
        },

        {
            'title': 'Dust Collection',
            'items': [
                {
                    'label': 'Dust collection efficiency',
                    'value': '99%',
                },
                {
                    'label': 'Upper dust collection',
                    'value': 'Dust collection blade guard',
                },
                {
                    'label': 'Lower dust collection',
                    'value': 'Advanced blade shrouding',
                },
            ],
        },

    ],

    'standard_equipment': [
        'Heavy-duty industrial iron and steel construction',
        'Industrial 36-inch T-Glide Fence Assembly',
        '36-inch rip capacity',
        'Patented blade safety system',
        'Automatic blade stopping on skin contact',
        'Blade retracts below the table during safety activation',
        'Advanced dust collection system',
        'Dust collection blade guard',
        'Heavy-duty cabinet saw construction',
    ],

    'tooling_included': [
        '(2) Cast Iron Extension Wings',
        '(1) Miter Gauge',
        '(1) Dust Collection Blade Guard',
        '(1) Riving Knife',
        '(2) Blade Wrenches',
        '(1) Push Stick',
        '(1) 10-inch Blade',
        '(1) Standard Brake Cartridge',
        '(1) Owner’s Manual',
        '(2) Hardware Packs',
        '(1) 3mm Hex Key',
        '(1) 5mm Hex Key',
        '(1) 8mm Hex Key',
        '(1) Blade Spacing Adjustment Gauge',
    ],

    'safety_protections': [
        'AGequipment patented blade safety system',
        'Blade stops in less than 5 milliseconds upon skin contact',
        'Blade drops below the table during safety activation',
        'Standard Brake Cartridge included',
    ],

    'accessory_note': (
        'Available configurations include Industrial 36-inch and '
        'Industrial 52-inch rip capacity options.'
    ),

    'electrical_note': (
        'Available power configuration: 3PH, 1PH, 230V, 60Hz. '
        'Verify the required electrical configuration before installation.'
    ),
},



'ag-sliding-table-saw': {
    'name': 'AG Sliding Table Saw',
    'model': 'AG-SCMSI400',
    'category': 'Sliding Table Saw',
    'badge': 'SLIDING TABLE SAW',
    'image': 'images/baby3.jpeg',

    'sku': 'AG-SCMSI400',

    'description': (
        'The AGequipment Nova SI 400 is AGequipment’s best-selling '
        'sliding table saw, known for its precision, efficiency, and '
        'compact design—ideal for small spaces without compromising '
        'reliability. Equipped with a powerful 11 HP three-phase motor '
        '(220V), it effortlessly handles thick solid wood and '
        'melamine-faced panels with accuracy. The saw unit supports a '
        '350mm (14-inch) main blade, with a maximum capacity of 400mm '
        '(15.75 inches) when the scoring blade is mounted, and features '
        'a split scoring blade for flawless, chip-free cuts. Its '
        'anodized aluminum sliding table with hardened steel guides '
        'provides a smooth 10.5-foot squaring stroke, ensuring stability '
        'and ease of use. Designed for professionals who demand high '
        'performance and durability, the AGequipment Nova SI 400 is a '
        'trusted choice for precision and productivity.'
    ),

    'specification_groups': [

        {
            'title': 'Motor and Power',
            'items': [
                {
                    'label': 'Motor power',
                    'value': '11 HP',
                },
                {
                    'label': 'Motor configuration',
                    'value': 'Three-phase',
                },
                {
                    'label': 'Voltage',
                    'value': '220 V',
                },
            ],
        },

        {
            'title': 'Saw Blade and Scoring Unit',
            'items': [
                {
                    'label': 'Main saw blade diameter',
                    'value': '350 mm (14 inches)',
                },
                {
                    'label': 'Maximum blade capacity with scoring blade',
                    'value': '400 mm (15.75 inches)',
                },
                {
                    'label': 'Scoring blade',
                    'value': 'Expandable split scoring blade',
                },
                {
                    'label': 'Scoring unit',
                    'value': 'Independent powered scoring unit',
                },
            ],
        },

        {
            'title': 'Sliding Table and Fence',
            'items': [
                {
                    'label': 'Sliding table construction',
                    'value': 'Anodized aluminum alloy',
                },
                {
                    'label': 'Guide system',
                    'value': 'Hardened steel guides',
                },
                {
                    'label': 'Squaring stroke',
                    'value': '10.5 feet',
                },
                {
                    'label': 'Parallel fence ripping capacity',
                    'value': '1,270 mm',
                },
                {
                    'label': 'Squaring fence',
                    'value': 'Telescopic squaring fence with 2 flip-over stops',
                },
            ],
        },

        {
            'title': 'Dust Extraction',
            'items': [
                {
                    'label': 'Overhead saw guard',
                    'value': 'Integrated dust extraction',
                },
                {
                    'label': 'Dust outlet diameter',
                    'value': '80 mm',
                },
            ],
        },

    ],

    'standard_equipment': [

        'Anodized aluminum alloy carriage on hardened steel guides',
        'Mechanical bending system for securing carriage guides',
        '10 years of AGequipment guarantee for the carriage sliding system',

        'AGequipment Thundercut Optimizer/Sequencer App for compatible tablets',
        'Machine stock, material and panel magazine management',
        'Project creation and modification',
        'Import projects from compatible furniture design software using cpout files',
        'Import cutting lists',
        'Cutting list optimization with integrated optimization software',
        '3D cutting sequencer to guide machine setup',
        'Barcode label printing through compatible Bluetooth label printers',

        'Overhead saw guard with incorporated dust extraction',
        'Saw unit lifting and tilting through front-mounted hand wheels',
        'Mechanical readout of saw unit tilt',
        'Independent powered scoring unit',
        'External scoring blade setup and positioning stops',
        'Mechanical vertical and horizontal scoring adjustments',
        'Front-access scoring adjustment levers',

        'Squaring frame',
        'Telescopic squaring fence with two flip-over stops',
        'Metric rule tilted towards the operator',
        'Swinging arm support',
        'Idle roller for easier panel loading and unloading',
        'Outfeed table extensions',

        'Manual rip fence with metric/imperial position reading',
        'Micrometric rip fence adjustment',
        'Rectified 45 mm diameter steel guide bar',
        'Aluminum fence extrusion included',
        '1,270 mm ripping capacity on parallel fence',
    ],

    'tooling_included': [
        'Qty. 1 saw blade 350 mm (57.04.16)',
        'Qty. 1 expandable scoring blade (53.03.40)',
        'Push stick and push handle',
        'Toolbox',
        'Wrenches',
        'Allen wrenches',
        'User manual',
        'Spare parts catalog',
    ],

    'safety_protections': [
        'Emergency pushbutton located on the front machine side',
        'Overload protection',
        'Overhead saw guard with incorporated dust extraction',
        '80 mm dust extraction outlet',
        'Automatic brake on main blade',
        'Main power switch can be locked in the off position with a padlock',
        'Auxiliary low voltage circuit (110V)',
        'CSA-rated electrical components, including cables',
    ],

    'electrical_note': (
        'The machine is equipped with an 11 HP three-phase motor '
        'rated at 220V. Verify the electrical supply requirements '
        'before installation.'
    ),

    'accessory_note': (
        'The AGequipment Thundercut Optimizer/Sequencer App is '
        'available for compatible iPadOS and Android tablets. '
        'Activation is through the QR code supplied with the machine.'
    ),
},


}


def product_detail(request, slug):
    try:
        logger.info("Product requested: %s", slug)

        product = PRODUCTS.get(slug)

        if not product:
            raise Http404('Product not found')

        specs = [
            item
            for group in product.get('specification_groups', [])
            for item in group.get('items', [])
        ]

        product_data = {
            **product,
            'specs': specs,
            'features': product.get('standard_equipment', []),
        }

        return render(
            request,
            'details.html',
            {
                'product': product_data,
                'slug': slug,
            }
        )

    except Exception:
        logger.exception("Product detail error for slug: %s", slug)
        raise


        