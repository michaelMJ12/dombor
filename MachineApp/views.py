import logging
logger = logging.getLogger(__name__)
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from MachineApp.services.email_service import QuoteEmailService
from .models import Quote, Video
import json
from django.templatetags.static import static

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
    'ag-class-tf130': {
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


'ics32230-tgi321': {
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



'ag-scmsi400': {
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


'agws-18sfx': {
    'name': 'AG Equipment 18" Bandsaw',
    'model': 'AGWS-18SFX',
    'sku': 'AG1-549',
    'category': 'Bandsaw',
    'badge': 'PREMIUM BANDSAW',
    'image': 'images/baby7.jpeg',

    'description': (
        'The AGWS-18SFX 18-inch Bandsaw is designed for efficient and '
        'reliable woodworking performance in both home and professional '
        'workshops. Its 1.75 HP motor provides ample power for a variety '
        'of woodworking tasks. It features a safety foot brake for '
        'immediate blade stoppage, ergonomic adjustment knobs and '
        'handwheels, and a blade tracking window for accurate blade '
        'alignment. Dual 4-inch dust collection ports help remove dust '
        'and chips at the source. A heavy-duty blade tensioning system '
        'with a visible scale, rigid four-sided guide post, and durable '
        'cast iron trunnion provide stability and precision during cutting.'
    ),

    'specification_groups': [
        {
            'title': 'Motor and Electrical Requirements',
            'items': [
                {'label': 'Motor power', 'value': '1.75 HP'},
                {'label': 'Motor voltage', 'value': '115V'},
                {'label': 'Motor phase', 'value': 'Single-phase (1PH)'},
                {'label': 'Prewired voltage', 'value': '115V'},
                {'label': 'Motor amps', 'value': '15/7.5'},
                {'label': 'Recommended circuit size', 'value': '20 Amps'},
                {'label': 'Blade speed', 'value': '3100 SFPM'},
            ],
        },
        {
            'title': 'Cutting Capacity and Blade',
            'items': [
                {'label': 'Bandsaw size / wheel diameter', 'value': '18-1/2 inches'},
                {'label': 'Cutting capacity width', 'value': '18 inches'},
                {'label': 'Cutting capacity height', 'value': '16 inches'},
                {'label': 'Blade length', 'value': '150 inches'},
                {'label': 'Blade width range', 'value': '1/8" to 1-1/4"'},
                {'label': 'Minimum saw blade width', 'value': '1/8 inch'},
                {'label': 'Maximum saw blade width', 'value': '1-1/4 inches'},
            ],
        },
        {
            'title': 'Worktable',
            'items': [
                {'label': 'Table size', 'value': '27-1/4" × 20" × 1-5/8"'},
                {'label': 'Table height from floor', 'value': '37 inches'},
                {'label': 'Table tilt', 'value': '-5° to 45°'},
                {'label': 'Table T-slot', 'value': '3/4 inch'},
            ],
        },
        {
            'title': 'Dust Collection',
            'items': [
                {'label': 'Dust collection ports', 'value': '2 ports'},
                {'label': 'Dust port outside diameter', 'value': '4 inches each'},
                {'label': 'Minimum required dust collection', 'value': '600 CFM'},
            ],
        },
        {
            'title': 'Machine Dimensions and Weight',
            'items': [
                {'label': 'Height', 'value': '79 inches'},
                {'label': 'Length', 'value': '32 inches'},
                {'label': 'Width', 'value': '38 inches'},
                {'label': 'Gross weight', 'value': '470 lbs'},
                {'label': 'Net weight', 'value': '383 lbs'},
            ],
        },
    ],

    'standard_equipment': [
        '1.75 HP motor for woodworking applications',
        'Safety foot brake for immediate blade stoppage',
        'Ergonomically designed adjustment knobs and handwheels',
        'Blade tracking window',
        'Dual 4-inch dust collection ports',
        'Heavy-duty blade tensioning system with visible scale',
        'Rigid four-sided guide post',
        'Rack and pinion guide post adjustment',
        'Durable cast iron trunnion',
    ],

    'tooling_included': [],

    'safety_protections': [
        'Safety foot brake for immediate blade stoppage',
    ],

    'electrical_note': (
        'The machine is specified with a 1.75 HP single-phase motor '
        'and 115V prewired voltage. The recommended circuit size is '
        '20 Amps. Confirm electrical compatibility before installation.'
    ),

    'accessory_note': (
        'The machine includes dual 4-inch dust collection ports. '
        'A dust collection system capable of providing at least '
        '600 CFM is specified.'
    ),
},


'ag-nova-f410-xylent-jointer': {
    'name': 'AG Nova F 410 Xylent Jointer',
    'model': 'AGSCM-F410TP',
    'sku': 'AGSCM-F410TP',
    'category': 'Surface Planer / Jointer',
    'badge': 'HEAVY DUTY JOINTER',
    'image': 'images/baby5.jpeg',

    'description': (
        'The AGSCM Nova F 410 is a heavy-duty, long-bed 16-inch jointer '
        'built for precision and durability in demanding woodworking '
        'environments. Featuring robust cast iron tables and an '
        'adjustable tilting fence, this machine provides exceptional '
        'stability and accuracy. Equipped with the advanced Xylent '
        'helical cutterhead, it ensures a flawless finish while '
        'significantly reducing noise levels. With a spacious 102-3/4-inch '
        'total table length, including a 57-inch infeed and 45-1/2-inch '
        'outfeed, the Nova F 410 offers ample support for large workpieces. '
        'Powered by an 8 HP, three-phase motor at 220V, it delivers the '
        'strength and reliability professionals require. Additional '
        'features include a quick-change cutterhead system and a tilting '
        'fence from 0 to 45 degrees.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {'label': 'Machine name', 'value': 'Nova F 410 Xylent Surface Planer (Jointer)'},
                {'label': 'Model', 'value': 'AGSCM-F410TP'},
                {'label': 'Machine type', 'value': '16-inch Surface Planer / Jointer'},
                {'label': 'Cutterhead technology', 'value': 'XYLENT Silent Helical Cutterhead'},
                {'label': 'Cutterhead knives', 'value': '66 knives'},
            ],
        },
        {
            'title': 'Motor and Electrical Requirements',
            'items': [
                {'label': 'Motor power', 'value': '8 HP'},
                {'label': 'Motor phase', 'value': 'Three-phase (3PH)'},
                {'label': 'Voltage', 'value': '220V'},
                {'label': 'Frequency', 'value': '60Hz'},
            ],
        },
        {
            'title': 'Tables and Working Capacity',
            'items': [
                {'label': 'Total table length', 'value': '102.75 inches'},
                {'label': 'Infeed table length', 'value': '57 inches'},
                {'label': 'Outfeed table length', 'value': '45.5 inches'},
                {'label': 'Table construction', 'value': 'Ribbed cast iron tables'},
                {'label': 'Table movement', 'value': 'Parallelogram movement'},
            ],
        },
        {
            'title': 'Fence and Cutterhead',
            'items': [
                {'label': 'Fence type', 'value': 'Heavy anodized aluminum jointer fence'},
                {'label': 'Fence adjustment', 'value': 'Tilting from 0° to 45°'},
                {'label': 'Cutterhead', 'value': 'XYLENT Technology Silent Cutterhead'},
                {'label': 'Cutterhead knife system', 'value': '66 knives'},
                {'label': 'Additional knives', 'value': '10 additional knives and tools'},
                {'label': 'Cutterhead system', 'value': 'Quick-change cutterhead system'},
            ],
        },
        {
            'title': 'Packing and Accessories',
            'items': [
                {'label': 'Spare inserts kit', 'value': '10 spare inserts, 15 × 15 × 2.5 mm'},
                {'label': 'Spindle compatibility', 'value': 'XYLENT spindle'},
                {'label': 'Packing', 'value': 'Seaworthy packing'},
            ],
        },
    ],

    'standard_equipment': [
        'XYLENT Technology Silent Cutterhead with 66 knives',
        'Magnetic starter with overload protection',
        'Heavy anodized aluminum jointer fence',
        'Spring-type American cutterhead guard',
        '102.75-inch long table with ribbed cast iron tables',
        'Parallelogram movement of tables',
        '10 additional knives and tools',
        'Dust hood',
        'Quick-change cutterhead system',
        'Adjustable tilting fence from 0° to 45°',
    ],

    'tooling_included': [
        '10 additional knives and tools',
        '10 spare inserts kit (15 × 15 × 2.5 mm) for XYLENT spindle',
    ],

    'safety_protections': [
        'Spring-type American cutterhead guard',
        'Magnetic starter with overload protection',
    ],

    'electrical_note': (
        'The Nova F 410 is powered by an 8 HP, three-phase motor '
        'operating at 220V and 60Hz. Confirm electrical supply '
        'compatibility before installation.'
    ),

    'accessory_note': (
        'The European guard and additional overturning fence attachment '
        'are not standard equipment. The Nova F 410 comes standard with '
        'an American guard and fence that meet U.S. OSHA requirements.'
    ),
},



'ag-balestrini-power': {
    'name': 'AG Balestrini Power Machining Centre',
    'model': 'AG Balestrini Power',
    'category': 'Woodworking Machining Centre',
    'badge': 'COMPACT MACHINING CENTRE',
    'image': 'images/baby6.jpeg',

    'description': (
        'The Balestrini Power is an innovative range of AGequipment '
        'machining centres designed for high operating flexibility, '
        'meeting the increasingly demanding requirements of the '
        'woodworking industry. It can be configured into various '
        'specific solutions to achieve maximum productivity. Its '
        'compact dimensions make bench handling easier during setup '
        'for machining turnover without limiting the potential of '
        'the machining centre. Different models are available with '
        'varying gantry dimensions, allowing the machine to process '
        'larger and more voluminous workpieces.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {
                    'label': 'Product name',
                    'value': 'Balestrini Power',
                },
                {
                    'label': 'Machine type',
                    'value': 'Woodworking Machining Centre',
                },
                {
                    'label': 'Machine configuration',
                    'value': 'Multiple configurable solutions',
                },
                {
                    'label': 'Design',
                    'value': 'Compact dimensions',
                },
                {
                    'label': 'Gantry configuration',
                    'value': 'Various gantry dimensions available',
                },
            ],
        },
        {
            'title': 'Operating Unit',
            'items': [
                {
                    'label': 'Electrospindles',
                    'value': 'Liquid-cooled electrospindles',
                },
                {
                    'label': 'Balancing system',
                    'value': 'Available with closed-circuit balancing system',
                },
                {
                    'label': 'System benefit',
                    'value': 'Reduces waste and increases savings',
                },
            ],
        },
        {
            'title': 'COMBI Tables',
            'items': [
                {
                    'label': 'Workpiece alignment',
                    'value': 'Tables designed for proper alignment of workpieces',
                },
                {
                    'label': 'Clamping system',
                    'value': 'Pneumatic clamping or vacuum',
                },
                {
                    'label': 'Table positioning',
                    'value': 'Horizontal or vertical operation',
                },
            ],
        },
        {
            'title': 'PORTAL Configuration',
            'items': [
                {
                    'label': 'Machining capability',
                    'value': 'Five-sided machining',
                },
                {
                    'label': 'Operating head',
                    'value': 'Can be positioned in any direction',
                },
            ],
        },
        {
            'title': 'Worktable',
            'items': [
                {
                    'label': 'Worktable design',
                    'value': 'Mobile and modular worktable',
                },
                {
                    'label': 'Worktable components',
                    'value': 'Equipped with crossbars',
                },
                {
                    'label': 'Setup',
                    'value': 'Easy setup and high flexibility',
                },
                {
                    'label': 'Two-worktable version',
                    'value': 'Supports pendulum machining',
                },
            ],
        },
    ],

    'standard_equipment': [
        'Liquid-cooled electrospindles',
        'Available closed-circuit balancing system',
        'COMBI tables for proper workpiece alignment',
        'Pneumatic clamping or vacuum workpiece holding',
        'Tables suitable for horizontal and vertical operation',
        'PORTAL configuration for five-sided machining',
        'Operating head positionable in any direction',
        'Mobile and modular worktable',
        'Worktable equipped with crossbars',
        'Two-worktable version for pendulum machining',
    ],

    'tooling_included': [],

    'safety_protections': [],

    'electrical_note': (
        'Specific motor power, voltage, phase and electrical '
        'requirements were not provided in the supplied product '
        'information. Confirm the required configuration with '
        'the manufacturer before installation.'
    ),

    'accessory_note': (
        'The Balestrini Power can be configured into different '
        'machining solutions. Available configurations include '
        'different gantry dimensions and worktable arrangements.'
    ),
},




'ag-115': {
    'name': 'AG Industrial Panel Saw AG2',
    'model': 'AG2 115 / AG2 130',
    'category': 'Industrial Panel Saw',
    'badge': 'INDUSTRIAL PANEL SAW',
    'image': 'images/baby8.jpeg',

    'description': (
        'The AG Industrial Panel Saw AG2 series is designed for '
        'high-performance industrial panel cutting, delivering '
        'exceptional cutting precision, speed and productivity. '
        'Available in AG2 115 and AG2 130 models, the machine '
        'combines advanced electronic blade control, high-speed '
        'carriage movement and intelligent cutting technologies '
        'to achieve excellent finishing standards. The AG2 115 '
        '(3800) configuration features a 12-foot front-loading '
        'system, 4.52-inch blade projection, 30HP main motor, '
        'servo-controlled double-side aligner, THK carriage guides, '
        'trim management and an air cushion base. Its advanced '
        'HI-TRONIC technology, FLEXCUT system and electronic '
        'SAW-SET device provide increased operational flexibility, '
        'faster machining cycles and precise tool adjustments.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {
                    'label': 'Product name',
                    'value': 'AG Industrial Panel Saw AG2',
                },
                {
                    'label': 'Machine type',
                    'value': 'Industrial Panel Saw',
                },
                {
                    'label': 'Available models',
                    'value': 'AG2 115 / AG2 130',
                },
                {
                    'label': 'AG2 115 configuration',
                    'value': 'AG2 115 (3800)',
                },
                {
                    'label': 'Loading configuration',
                    'value': '12-foot Front Load',
                },
                {
                    'label': 'Blade projection',
                    'value': '4.52 inches',
                },
                {
                    'label': 'Main motor',
                    'value': '30 HP',
                },
                {
                    'label': 'Installation',
                    'value': 'Included',
                },
            ],
        },
        {
            'title': 'Carriage & Alignment System',
            'items': [
                {
                    'label': 'Carriage technology',
                    'value': 'HI-TRONIC Vertical Stroke Device',
                },
                {
                    'label': 'Carriage guides',
                    'value': 'THK Guides on Carriage',
                },
                {
                    'label': 'Guide system',
                    'value': 'Prismatic Guides with Recirculating Spheres',
                },
                {
                    'label': 'Alignment system',
                    'value': 'Double Side Aligner',
                },
                {
                    'label': 'Aligner control',
                    'value': 'Servo-controlled',
                },
                {
                    'label': 'Guide system advantage',
                    'value': 'Maximum linearity and minimum friction',
                },
            ],
        },
        {
            'title': 'Cutting Performance & Productivity',
            'items': [
                {
                    'label': 'Cutting quality',
                    'value': 'High-quality finishing and precision cutting',
                },
                {
                    'label': 'Blade control',
                    'value': 'Total electronic control of the blades',
                },
                {
                    'label': 'Maximum carriage speed',
                    'value': 'Up to 170 m/min',
                },
                {
                    'label': 'Feeding operation',
                    'value': 'High-speed feeding and return strokes',
                },
                {
                    'label': 'Lubrication system',
                    'value': 'Centralised lubrication with control verification',
                },
                {
                    'label': 'Maintenance advantage',
                    'value': 'Centralised lubrication designed to minimise maintenance',
                },
                {
                    'label': 'Trim management',
                    'value': 'Integrated Trim Management',
                },
            ],
        },
        {
            'title': 'FLEXCUT 1/D and 1/S Technology',
            'items': [
                {
                    'label': 'Technology',
                    'value': 'FLEXCUT 1/D and FLEXCUT 1/S',
                },
                {
                    'label': 'Pusher configuration',
                    'value': 'Two pushers with completely independent strokes',
                },
                {
                    'label': 'Processing capability',
                    'value': 'Simultaneous processing of several bars with different cuts',
                },
                {
                    'label': 'Productivity advantage',
                    'value': 'Reduced machining cycle times and more cuts in less time',
                },
                {
                    'label': '1/S configuration',
                    'value': 'Single gripper with two independent cutting axes',
                },
                {
                    'label': '1/D configuration',
                    'value': 'Two grippers with double fingers',
                },
                {
                    'label': 'Gripper flexibility',
                    'value': 'Second gripper can be excluded in the 1/D configuration',
                },
                {
                    'label': 'Cutting flexibility',
                    'value': 'Supports varying widths of gripped strips',
                },
            ],
        },
        {
            'title': 'SAW-SET Electronic Tool Adjustment',
            'items': [
                {
                    'label': 'Tool adjustment system',
                    'value': 'Electronic SAW-SET Device',
                },
                {
                    'label': 'Adjustment method',
                    'value': 'Fast and precise electronic tool setting',
                },
                {
                    'label': 'Adjustment time',
                    'value': 'Tool adjustment in a few seconds',
                },
                {
                    'label': 'Operational advantage',
                    'value': 'Simplified tool changing and increased productivity',
                },
                {
                    'label': 'User experience',
                    'value': 'Intuitive machine operation',
                },
            ],
        },
        {
            'title': 'Machine Base & Equipment',
            'items': [
                {
                    'label': 'Base system',
                    'value': 'Air Cushion Base',
                },
                {
                    'label': 'Saw adjustment',
                    'value': 'SAW-SET Electronic Setting',
                },
                {
                    'label': 'Alignment equipment',
                    'value': 'Servo Double Side Aligner',
                },
                {
                    'label': 'Carriage equipment',
                    'value': 'THK Guides',
                },
                {
                    'label': 'Waste management',
                    'value': 'Trim Management System',
                },
            ],
        },
    ],

    'standard_equipment': [
        '12-foot Front Load configuration (AG2 115 - 3800)',
        '4.52-inch Blade Projection',
        '30HP Main Motor',
        'Electronic SAW-SET tool adjustment system',
        'Servo-controlled Double Side Aligner',
        'THK Guides on Carriage',
        'HI-TRONIC Vertical Stroke Device',
        'Prismatic Guides with Recirculating Spheres',
        'Centralised Lubrication System',
        'FLEXCUT 1/D and 1/S technology',
        'Independent dual-pusher system',
        'Air Cushion Base',
        'Trim Management System',
        'Installation Included',
    ],

    'tooling_included': [
        'SAW-SET electronic tool adjustment system',
    ],

    'safety_protections': [],

    'electrical_note': (
        'The AG2 115 configuration is specified with a 30HP main '
        'motor. Detailed electrical requirements, including voltage, '
        'frequency, phase and auxiliary motor specifications, '
        'were not provided. Confirm the electrical configuration '
        'with the manufacturer before installation.'
    ),

    'accessory_note': (
        'The AG2 series offers FLEXCUT 1/D and 1/S configurations. '
        'The 1/S version uses a single gripper with two independent '
        'cutting axes, while the 1/D version features two double-finger '
        'grippers, with the second gripper capable of being excluded. '
        'Confirm the selected configuration and available options '
        'when requesting a quotation.'
    ),
},


'ag-ek90': {
    'name': 'AG-EK90 Multipurpose Drilling Rig',
    'model': 'AG-EK90',
    'category': 'Multipurpose Drilling Rig',
    'badge': 'MULTIPURPOSE DRILLING RIG',
    'image': 'images/baby9.jpeg',

    'description': (
        'The AG-EK90 is a versatile multipurpose drilling rig '
        'designed to handle a wide range of demanding drilling '
        'applications. Mounted on a Cat® 323 Next Gen excavator '
        'base, this advanced drilling machine supports micropile '
        'installation, jet grouting, segmented flight auger '
        'drilling and tieback operations. Its innovative design '
        'allows simple conversion between different drilling '
        'applications, providing flexibility and operational '
        'efficiency. Equipped with radio remote control, the '
        'machine offers fast and safe operation from either '
        'the remote control or the excavator cab. Its integrated '
        'parallelogram, mast vertical slide and rotary shift '
        'slide provide enhanced positioning flexibility for '
        'multiple drilling processes.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {
                    'label': 'Product name',
                    'value': 'AG-EK90',
                },
                {
                    'label': 'Machine type',
                    'value': 'Multipurpose Drilling Rig',
                },
                {
                    'label': 'Standard chassis',
                    'value': 'Cat® 323 Next Gen',
                },
                {
                    'label': 'Machine configuration',
                    'value': 'Excavator-mounted drilling rig',
                },
                {
                    'label': 'Applications',
                    'value': 'Micropile, Jet Grouting, Segmented Flight Auger and Tiebacks',
                },
                {
                    'label': 'Application conversion',
                    'value': 'Simple conversion between drilling applications',
                },
            ],
        },
        {
            'title': 'Engine & Power System',
            'items': [
                {
                    'label': 'Base machine',
                    'value': 'Cat® 323 Next Gen Excavator',
                },
                {
                    'label': 'Engine',
                    'value': 'Cat® C7.1 ACERT',
                },
                {
                    'label': 'Emission standard',
                    'value': 'Tier 4 Final',
                },
                {
                    'label': 'Installed power',
                    'value': '172 HP / 128 kW',
                },
                {
                    'label': 'Maximum torque',
                    'value': '34,000 ft-lbs / 4,700 kg.m',
                },
                {
                    'label': 'Engine advantage',
                    'value': 'Fuel-efficient engine performance',
                },
            ],
        },
        {
            'title': 'Undercarriage System',
            'items': [
                {
                    'label': 'Undercarriage model',
                    'value': 'Caterpillar® VH4830/3675/600',
                },
                {
                    'label': 'Undercarriage type',
                    'value': 'Variable Undercarriage',
                },
                {
                    'label': 'Frame construction',
                    'value': 'Reinforced H-Style Frame',
                },
                {
                    'label': 'Design advantage',
                    'value': 'Variable undercarriage configuration for operational stability',
                },
            ],
        },
        {
            'title': 'Mast & Drilling System',
            'items': [
                {
                    'label': 'Mast construction',
                    'value': 'Reinforced Mast',
                },
                {
                    'label': 'Mast material',
                    'value': 'High-resistance Weldox 700 Steel',
                },
                {
                    'label': 'Mast positioning',
                    'value': 'Vertical Mast Slide',
                },
                {
                    'label': 'Rotary positioning',
                    'value': 'Rotary Shift Slide',
                },
                {
                    'label': 'Positioning system',
                    'value': 'Integrated Parallelogram System',
                },
                {
                    'label': 'Operational flexibility',
                    'value': 'Multiple drilling process positioning',
                },
            ],
        },
        {
            'title': 'Drilling Performance',
            'items': [
                {
                    'label': 'Double clamp maximum diameter',
                    'value': '18 inches / 457 mm',
                },
                {
                    'label': 'Single pass stroke',
                    'value': '53 ft 2 in / 16,200 mm',
                },
                {
                    'label': 'Crowd extraction force',
                    'value': '44,000 lbf / 20,000 kgf',
                },
                {
                    'label': 'Maximum torque',
                    'value': '34,000 ft-lbs / 4,700 kg.m',
                },
            ],
        },
        {
            'title': 'Weight Specifications',
            'items': [
                {
                    'label': 'Operation / Transport Weight',
                    'value': '72,500 lbf / 33,000 kg',
                },
            ],
        },
        {
            'title': 'Control & Monitoring System',
            'items': [
                {
                    'label': 'Control system',
                    'value': 'Radio Remote Control',
                },
                {
                    'label': 'Operation methods',
                    'value': 'Remote Control or Excavator Cab',
                },
                {
                    'label': 'Machine monitoring',
                    'value': 'Cat® VisionLink',
                },
                {
                    'label': 'Monitoring capability',
                    'value': 'Online machine operation and maintenance data monitoring',
                },
                {
                    'label': 'Safety advantage',
                    'value': 'Fast and safe remote operation',
                },
            ],
        },
    ],

    'standard_equipment': [
        'Cat® 323 Next Gen Excavator Base',
        'Cat® C7.1 ACERT Tier 4 Final Engine',
        '172 HP / 128 kW Installed Power',
        'Caterpillar® Variable Undercarriage VH4830/3675/600',
        'Reinforced H-Style Undercarriage Frame',
        'Reinforced Weldox 700 Steel Mast',
        'Vertical Mast Slide',
        'Rotary Shift Slide',
        'Integrated Parallelogram System',
        'Radio Remote Control',
        'Cat® VisionLink Monitoring System',
    ],

    'tooling_included': [],

    'safety_protections': [
        'Radio Remote Control for safe machine operation',
        'Operation available from remote control or excavator cab',
    ],

    'electrical_note': (
        'The machine is powered by the Cat® C7.1 ACERT Tier 4 '
        'Final engine, with an installed power rating of 172 HP '
        '(128 kW). Detailed auxiliary electrical requirements '
        'were not provided in the supplied specifications.'
    ),

    'accessory_note': (
        'The AG-EK90 supports multiple drilling configurations, '
        'including micropile, jet grouting, segmented flight '
        'auger and tieback applications. Its design allows '
        'conversion between applications. Confirm the required '
        'drilling configuration, tooling and accessories with '
        'the manufacturer when requesting a quotation.'
    ),
},

'ag-cr18': {
    'name': 'AG-CR18 Micropile Drilling Rig',
    'model': 'AG-CR18',
    'category': 'Micropile Drilling Rig',
    'badge': 'ADVANCED DRILLING RIG',
    'image': 'images/baby10.jpeg',

    'description': (
        'The AG-CR18 is an advanced drilling rig engineered to '
        'deliver exceptional reliability, robustness and productivity '
        'for demanding drilling operations. Developed through the '
        'expertise of CZM designers, the CR18 represents an evolution '
        'in micropile drilling machine technology, combining powerful '
        'engine performance, advanced hydraulic optimization and '
        'intelligent power management. Equipped with a Cummins B6.7 '
        'engine delivering 310 HP, the machine provides impressive '
        'rotary torque, variable rotary speed and powerful feed and '
        'extraction capabilities. Its advanced Power Management System '
        '(PMS) and optimized hydraulic system are designed to improve '
        'operational efficiency, productivity and performance. With '
        'radio-controlled operation, optional double or triple clamps '
        'and a compact yet robust design, the AG-CR18 is built to '
        'meet the demanding requirements of micropile drilling '
        'applications.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {
                    'label': 'Product name',
                    'value': 'AG-CR18 Micropile Drilling Rig',
                },
                {
                    'label': 'Model',
                    'value': 'AG-CR18',
                },
                {
                    'label': 'Machine type',
                    'value': 'Advanced Micropile Drilling Rig',
                },
                {
                    'label': 'Primary application',
                    'value': 'Micropile Drilling',
                },
                {
                    'label': 'Design focus',
                    'value': 'Reliability, Robustness and Productivity',
                },
                {
                    'label': 'Control system',
                    'value': 'Radio Control',
                },
            ],
        },
        {
            'title': 'Engine & Power System',
            'items': [
                {
                    'label': 'Standard engine',
                    'value': 'Cummins B6.7',
                },
                {
                    'label': 'Installed power',
                    'value': '310 HP / 231 kW',
                },
                {
                    'label': 'Power management',
                    'value': 'Power Management System (PMS)',
                },
                {
                    'label': 'Hydraulic system',
                    'value': 'Optimized Hydraulic System',
                },
                {
                    'label': 'System advantage',
                    'value': 'Optimized power utilization and operational efficiency',
                },
            ],
        },
        {
            'title': 'Rotary System',
            'items': [
                {
                    'label': 'Standard rotary torque',
                    'value': '23,600 ft-lbs',
                },
                {
                    'label': 'Rotary torque (metric)',
                    'value': '32,000 Nm',
                },
                {
                    'label': 'Rotary speed',
                    'value': '82–168 rpm',
                },
                {
                    'label': 'Rotary performance',
                    'value': 'High torque and variable rotary speed',
                },
            ],
        },
        {
            'title': 'Drilling & Feed System',
            'items': [
                {
                    'label': 'Single pass stroke',
                    'value': '23 ft 6 in / 7,200 mm',
                },
                {
                    'label': 'Feed force',
                    'value': '27,000 lbf',
                },
                {
                    'label': 'Feed / Extraction force',
                    'value': '12,000 daN',
                },
                {
                    'label': 'Drilling capability',
                    'value': 'Micropile drilling applications',
                },
            ],
        },
        {
            'title': 'Clamp Configuration',
            'items': [
                {
                    'label': 'Clamp options',
                    'value': 'Optional Double or Triple Clamps',
                },
                {
                    'label': 'Available clamp diameter',
                    'value': '9.4 in / 240 mm',
                },
                {
                    'label': 'Available clamp diameter',
                    'value': '14 in / 355 mm',
                },
                {
                    'label': 'Available clamp diameter',
                    'value': '18.5 in / 470 mm',
                },
                {
                    'label': 'Available clamp diameter',
                    'value': '24.4 in / 620 mm',
                },
                {
                    'label': 'Configuration',
                    'value': 'Double or Triple Clamp Options',
                },
            ],
        },
        {
            'title': 'Control & Operation',
            'items': [
                {
                    'label': 'Operating control',
                    'value': 'Radio Control',
                },
                {
                    'label': 'Machine operation',
                    'value': 'Radio-controlled drilling operations',
                },
                {
                    'label': 'Operational advantage',
                    'value': 'Enhanced control and operational flexibility',
                },
            ],
        },
        {
            'title': 'Transport Specifications',
            'items': [
                {
                    'label': 'Transport weight',
                    'value': '53,131 lb / 24,100 kg',
                },
            ],
        },
    ],

    'standard_equipment': [
        'Cummins B6.7 Engine',
        '310 HP / 231 kW Installed Power',
        'Power Management System (PMS)',
        'Optimized Hydraulic System',
        '23,600 ft-lbs Standard Rotary Torque',
        '82–168 rpm Rotary Speed',
        '23 ft 6 in / 7,200 mm Single Pass Stroke',
        '27,000 lbf Feed / Extraction Force',
        'Radio Control System',
    ],

    'tooling_included': [],

    'safety_protections': [
        'Radio-controlled machine operation',
    ],

    'electrical_note': (
        'The AG-CR18 is equipped with a Cummins B6.7 engine '
        'delivering 310 HP (231 kW). Detailed auxiliary electrical '
        'specifications were not provided in the supplied product '
        'information. Confirm electrical requirements and machine '
        'configuration with the manufacturer.'
    ),

    'accessory_note': (
        'The AG-CR18 is available with optional double or triple '
        'clamp configurations. Available clamp diameters include '
        '9.4 inches (240 mm), 14 inches (355 mm), 18.5 inches '
        '(470 mm) and 24.4 inches (620 mm). Confirm the selected '
        'clamp configuration, tooling and accessories when '
        'requesting a quotation.'
    ),
},


'ag-cr25': {
    'name': 'AG-CR25 Micropile Drilling Rig',
    'model': 'AG-CR25',
    'category': 'Micropile Drilling Rig',
    'badge': 'ADVANCED DRILLING RIG',
    'image': 'images/baby11.jpeg',

    'description': (
        'The AG-CR25 Micropile Drilling Rig is a powerful '
        'and advanced drilling machine engineered for demanding '
        'foundation construction, micropile drilling and '
        'geotechnical applications. Designed to deliver reliable '
        'performance, operational efficiency and high drilling '
        'capability, the AG-CR25 combines a powerful Cummins B6.7 '
        'engine with an installed power output of 310 HP (231 kW). '
        'Its standard rotary system delivers 23,600 lb-in of '
        'rotary torque, providing substantial rotational power '
        'for demanding drilling operations. With an operating '
        'weight of 63,930 lb (28,750 kg), the AG-CR25 is built '
        'for heavy-duty foundation engineering and professional '
        'construction projects.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {
                    'label': 'Product name',
                    'value': 'AG-CR25 Micropile Drilling Rig',
                },
                {
                    'label': 'Model',
                    'value': 'AG-CR25',
                },
                {
                    'label': 'Machine type',
                    'value': 'Advanced Micropile Drilling Rig',
                },
                {
                    'label': 'Category',
                    'value': 'Micropile Drilling Equipment',
                },
                {
                    'label': 'Primary application',
                    'value': 'Micropile Drilling and Foundation Engineering',
                },
                {
                    'label': 'Machine classification',
                    'value': 'Heavy-Duty Drilling Rig',
                },
            ],
        },
        {
            'title': 'Engine & Power System',
            'items': [
                {
                    'label': 'Standard engine',
                    'value': 'Cummins B6.7',
                },
                {
                    'label': 'Installed power',
                    'value': '310 HP / 231 kW',
                },
                {
                    'label': 'Engine manufacturer',
                    'value': 'Cummins',
                },
                {
                    'label': 'Engine configuration',
                    'value': 'B6.7 Diesel Engine',
                },
            ],
        },
        {
            'title': 'Rotary System',
            'items': [
                {
                    'label': 'Standard rotary torque',
                    'value': '23,600 lb-in',
                },
                {
                    'label': 'Rotary torque (metric)',
                    'value': 'Approximately 2,666 Nm',
                },
                {
                    'label': 'Rotary performance',
                    'value': 'High-torque drilling capability',
                },
            ],
        },
        {
            'title': 'Machine Weight',
            'items': [
                {
                    'label': 'Operating weight',
                    'value': '63,930 lb / 28,750 kg',
                },
                {
                    'label': 'Weight classification',
                    'value': 'Heavy-Duty Drilling Equipment',
                },
            ],
        },
        {
            'title': 'Drilling Applications',
            'items': [
                {
                    'label': 'Primary application',
                    'value': 'Micropile Foundation Construction',
                },
                {
                    'label': 'Geotechnical application',
                    'value': 'Geotechnical Drilling',
                },
                {
                    'label': 'Foundation application',
                    'value': 'Foundation Reinforcement',
                },
                {
                    'label': 'Construction application',
                    'value': 'Infrastructure and Ground Engineering',
                },
            ],
        },
    ],

    'standard_equipment': [
        'Cummins B6.7 Standard Engine',
        '310 HP / 231 kW Installed Power',
        '23,600 lb-in Standard Rotary Torque',
        'Heavy-Duty Drilling Configuration',
        'Advanced Micropile Drilling Capability',
    ],

    'tooling_included': [],

    'safety_protections': [],

    'electrical_note': (
        'The AG-CR25 is powered by a Cummins B6.7 diesel engine '
        'delivering 310 HP (231 kW) installed power. Detailed '
        'auxiliary electrical specifications were not provided '
        'in the supplied product information. Confirm electrical '
        'requirements and machine configuration with the manufacturer.'
    ),

    'accessory_note': (
        'Specific optional tooling, accessories and clamp '
        'configurations for the AG-CR25 were not included in the '
        'supplied specifications. Contact AG Equipment to confirm '
        'available configurations, tooling options and accessories '
        'when requesting a quotation.'
    ),
},



'ag-ek200': {
    'name': 'AGequipment EK200 Drilling Rig',
    'model': 'AG-EK200',
    'category': 'Heavy-Duty Drilling Rig',
    'badge': 'HEAVY-DUTY DRILLING RIG',
    'image': 'images/baby12.jpeg',

    'description': (
        'The AGequipment EK200 is a heavy-duty drilling rig '
        'engineered for demanding drilling, foundation and '
        'large-scale construction applications. Built on the '
        'Cat® 340 Next Gen standard chassis, the EK200 combines '
        'powerful engine performance, exceptional torque and '
        'substantial drilling capacity. Its engine delivers '
        'an installed power output of 346 HP (258 kW), while '
        'its maximum torque reaches 193,360 ft-lbs '
        '(26,700 kg.m). Designed for demanding drilling '
        'operations, the machine offers a maximum drilling '
        'diameter of 11 ft (3,350 mm) and a standard drilling '
        'depth of 130 ft (39,000 mm). With a substantial '
        'operating weight, the EK200 is engineered to support '
        'heavy-duty drilling and large-scale foundation '
        'engineering projects.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {
                    'label': 'Product name',
                    'value': 'AGequipment EK200 Drilling Rig',
                },
                {
                    'label': 'Model',
                    'value': 'EK200',
                },
                {
                    'label': 'Machine type',
                    'value': 'Heavy-Duty Drilling Rig',
                },
                {
                    'label': 'Standard chassis',
                    'value': 'Cat® 340 Next Gen',
                },
                {
                    'label': 'Primary application',
                    'value': 'Heavy-Duty Drilling and Foundation Engineering',
                },
            ],
        },
        {
            'title': 'Engine & Power System',
            'items': [
                {
                    'label': 'Standard chassis',
                    'value': 'Cat® 340 Next Gen',
                },
                {
                    'label': 'Installed power',
                    'value': '346 HP / 258 kW',
                },
                {
                    'label': 'Power performance',
                    'value': 'High-Power Drilling Performance',
                },
            ],
        },
        {
            'title': 'Torque Performance',
            'items': [
                {
                    'label': 'Maximum torque',
                    'value': '193,360 ft-lbs',
                },
                {
                    'label': 'Maximum torque (metric)',
                    'value': '26,700 kg.m',
                },
                {
                    'label': 'Torque performance',
                    'value': 'High-Torque Drilling Capability',
                },
            ],
        },
        {
            'title': 'Drilling Capacity',
            'items': [
                {
                    'label': 'Maximum drilling diameter',
                    'value': '11 ft / 3,350 mm',
                },
                {
                    'label': 'Standard drilling depth',
                    'value': '130 ft / 39,000 mm',
                },
                {
                    'label': 'Drilling capability',
                    'value': 'Large-Diameter Drilling Applications',
                },
            ],
        },
        {
            'title': 'Machine Weight',
            'items': [
                {
                    'label': 'Operating weight',
                    'value': '138,000 lb / 67,200 kg',
                },
                {
                    'label': 'Machine classification',
                    'value': 'Heavy-Duty Drilling Equipment',
                },
            ],
        },
    ],

    'standard_equipment': [
        'Cat® 340 Next Gen Standard Chassis',
        '346 HP / 258 kW Installed Power',
        '193,360 ft-lbs Maximum Torque',
        '26,700 kg.m Maximum Torque (Metric)',
        '11 ft / 3,350 mm Maximum Drilling Diameter',
        '130 ft / 39,000 mm Standard Drilling Depth',
        'Heavy-Duty Drilling Configuration',
    ],

    'tooling_included': [],

    'safety_protections': [],

    'electrical_note': (
        'The AGequipment EK200 delivers an installed power '
        'output of 346 HP (258 kW). Detailed auxiliary '
        'electrical specifications were not provided in '
        'the supplied product information. Confirm electrical '
        'requirements and machine configuration with the '
        'manufacturer.'
    ),

    'accessory_note': (
        'Specific optional tooling, accessories and drilling '
        'configurations were not included in the supplied '
        'EK200 specifications. Contact AG Equipment to confirm '
        'available tooling, accessories and machine configurations '
        'when requesting a quotation.'
    ),
},



'ag-ek160usm': {
    'name': 'AG-EK160USM Drilling Rig',
    'model': 'AG-EK160USM',
    'category': 'Heavy-Duty Drilling Rig',
    'badge': 'HEAVY-DUTY DRILLING RIG',
    'image': 'images/baby13.jpeg',

    'description': (
        'The AGequipment AG-EK160USM is a heavy-duty drilling '
        'rig engineered for demanding foundation engineering, '
        'drilling and large-scale construction applications. '
        'Built on the Cat® 330 Next Gen standard chassis, the '
        'machine combines reliable power, high torque and '
        'substantial drilling capability. With an installed '
        'power output of 273 HP and maximum torque of '
        '167,340 ft-lbs, the AG-EK160USM is designed to handle '
        'demanding drilling operations. It offers a maximum '
        'drilling diameter of 10 ft and a maximum drilling '
        'depth of 60 ft. With an operating weight of 103,500 lb, '
        'this machine is engineered for professional foundation '
        'and heavy-duty drilling projects.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {
                    'label': 'Product name',
                    'value': 'AG-EK160USM Drilling Rig',
                },
                {
                    'label': 'Model',
                    'value': 'AG-EK160USM',
                },
                {
                    'label': 'Machine type',
                    'value': 'Heavy-Duty Drilling Rig',
                },
                {
                    'label': 'Standard chassis',
                    'value': 'Cat® 330 Next Gen',
                },
                {
                    'label': 'Primary application',
                    'value': 'Foundation and Heavy-Duty Drilling',
                },
            ],
        },
        {
            'title': 'Engine & Power System',
            'items': [
                {
                    'label': 'Standard chassis',
                    'value': 'Cat® 330 Next Gen',
                },
                {
                    'label': 'Installed power',
                    'value': '273 HP',
                },
            ],
        },
        {
            'title': 'Torque Performance',
            'items': [
                {
                    'label': 'Maximum torque',
                    'value': '167,340 ft-lbs',
                },
            ],
        },
        {
            'title': 'Drilling Capacity',
            'items': [
                {
                    'label': 'Maximum drilling diameter',
                    'value': '10 ft',
                },
                {
                    'label': 'Maximum drilling depth',
                    'value': '60 ft',
                },
            ],
        },
        {
            'title': 'Machine Weight',
            'items': [
                {
                    'label': 'Operating weight',
                    'value': '103,500 lb',
                },
            ],
        },
    ],

    'standard_equipment': [
        'Cat® 330 Next Gen Standard Chassis',
        '273 HP Installed Power',
        '167,340 ft-lbs Maximum Torque',
        '10 ft Maximum Drilling Diameter',
        '60 ft Maximum Drilling Depth',
        '103,500 lb Operating Weight',
        'Heavy-Duty Drilling Configuration',
    ],

    'tooling_included': [],

    'safety_protections': [],

    'electrical_note': (
        'The AG-EK160USM is specified with an installed power '
        'output of 273 HP. Detailed auxiliary electrical '
        'specifications were not provided in the supplied '
        'product information. Confirm electrical requirements '
        'and machine configuration with the manufacturer.'
    ),

    'accessory_note': (
        'Specific optional tooling, accessories and drilling '
        'configurations were not included in the supplied '
        'AG-EK160USM specifications. Contact AG Equipment to '
        'confirm available tooling, accessories and machine '
        'configurations when requesting a quotation.'
    ),
},


'ag-ek90m': {
    'name': 'AG-EK90M Drilling Rig',
    'model': 'AG-EK90M',
    'category': 'Heavy-Duty Drilling Rig',
    'badge': 'HEAVY-DUTY DRILLING RIG',
    'image': 'images/baby15.jpeg',

    'description': (
        'The AG-EK90M is a heavy-duty drilling rig engineered for '
        'reliable performance and efficient drilling operations. '
        'Built on the CAT 323 Next Gen standard chassis, the machine '
        'features an installed power output of 164 HP (122 kW), '
        'providing dependable power for demanding drilling tasks. '
        'With a maximum torque of 34,000 ft.lbs (4,700 kg.m) and '
        'a maximum drilling diameter of 18 inches (457 mm), the '
        'AG-EK90M is designed to deliver strong drilling capability '
        'in a robust machine configuration. Its operating weight '
        'of 72,500 lb (33,000 kg) provides a substantial platform '
        'for demanding site operations.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {'label': 'Product name', 'value': 'AG-EK90M Drilling Rig'},
                {'label': 'Model', 'value': 'AG-EK90M'},
                {'label': 'Machine type', 'value': 'Heavy-Duty Drilling Rig'},
                {'label': 'Standard chassis', 'value': 'CAT 323 Next Gen'},
            ],
        },
        {
            'title': 'Engine & Power System',
            'items': [
                {'label': 'Standard chassis', 'value': 'CAT 323 Next Gen'},
                {'label': 'Installed power', 'value': '164 HP'},
                {'label': 'Installed power (metric)', 'value': '122 kW'},
            ],
        },
        {
            'title': 'Torque Performance',
            'items': [
                {'label': 'Maximum torque', 'value': '34,000 ft.lbs'},
                {'label': 'Maximum torque (metric)', 'value': '4,700 kg.m'},
            ],
        },
        {
            'title': 'Drilling Capacity',
            'items': [
                {'label': 'Maximum drilling diameter', 'value': '18 inches'},
                {'label': 'Maximum drilling diameter (metric)', 'value': '457 mm'},
            ],
        },
        {
            'title': 'Machine Weight',
            'items': [
                {'label': 'Operating weight', 'value': '72,500 lb'},
                {'label': 'Operating weight (metric)', 'value': '33,000 kg'},
            ],
        },
    ],

    'standard_equipment': [
        'CAT 323 Next Gen Standard Chassis',
        '164 HP / 122 kW Installed Power',
        '34,000 ft.lbs Maximum Torque',
        '18 inches / 457 mm Maximum Drilling Diameter',
    ],

    'tooling_included': [],

    'safety_protections': [],

    'electrical_note': (
        'The AG-EK90M is specified with an installed power output '
        'of 164 HP (122 kW). Detailed auxiliary electrical system '
        'specifications were not provided. Confirm the electrical '
        'requirements and machine configuration with the manufacturer.'
    ),

    'accessory_note': (
        'Specific drilling tools, accessories and optional equipment '
        'were not included in the supplied specifications. Contact '
        'AG Equipment to confirm available tooling, attachments and '
        'machine configurations when requesting a quotation.'
    ),
},

'ag-ek240': {
    'name': 'AG-EK240 Drilling Rig',
    'model': 'AG-EK240',
    'category': 'Heavy-Duty Drilling Rig',
    'badge': 'HEAVY-DUTY DRILLING RIG',
    'image': 'images/baby16.jpeg',

    'description': (
        'The AG-EK240 is a high-performance drilling rig engineered '
        'for demanding drilling operations requiring substantial power, '
        'high torque and deep drilling capability. Built on the '
        'Cat® 340 Next Gen standard chassis, the machine delivers '
        'an installed power output of 346 HP (258 kW) and maximum '
        'torque of 209,000 ft.lbs (29,000 kg.m). With a standard '
        'drilling depth of 13 ft (4,000 mm) and a maximum drilling '
        'depth of 130 ft (39,000 mm), the AG-EK240 is designed to '
        'support a wide range of heavy-duty drilling applications. '
        'Its operating weight of 165,000 lb (75,000 kg) provides '
        'a substantial machine platform for demanding site operations.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {'label': 'Product name', 'value': 'AG-EK240 Drilling Rig'},
                {'label': 'Model', 'value': 'AG-EK240'},
                {'label': 'Machine type', 'value': 'Heavy-Duty Drilling Rig'},
                {'label': 'Standard chassis', 'value': 'Cat® 340 Next Gen'},
            ],
        },
        {
            'title': 'Engine & Power System',
            'items': [
                {'label': 'Standard chassis', 'value': 'Cat® 340 Next Gen'},
                {'label': 'Installed power', 'value': '346 HP'},
                {'label': 'Installed power (metric)', 'value': '258 kW'},
            ],
        },
        {
            'title': 'Torque Performance',
            'items': [
                {'label': 'Maximum torque', 'value': '209,000 ft.lbs'},
                {'label': 'Maximum torque (metric)', 'value': '29,000 kg.m'},
            ],
        },
        {
            'title': 'Drilling Capacity',
            'items': [
                {'label': 'Standard drilling depth', 'value': '13 ft'},
                {'label': 'Standard drilling depth (metric)', 'value': '4,000 mm'},
                {'label': 'Maximum drilling depth', 'value': '130 ft'},
                {'label': 'Maximum drilling depth (metric)', 'value': '39,000 mm'},
            ],
        },
        {
            'title': 'Machine Weight',
            'items': [
                {'label': 'Operating weight', 'value': '165,000 lb'},
                {'label': 'Operating weight (metric)', 'value': '75,000 kg'},
            ],
        },
    ],

    'standard_equipment': [
        'Cat® 340 Next Gen Standard Chassis',
        '346 HP / 258 kW Installed Power',
        '209,000 ft.lbs Maximum Torque',
        '13 ft / 4,000 mm Standard Drilling Depth',
        '130 ft / 39,000 mm Maximum Drilling Depth',
    ],

    'tooling_included': [],

    'safety_protections': [],

    'electrical_note': (
        'The AG-EK240 is specified with an installed power output '
        'of 346 HP (258 kW). Detailed auxiliary electrical system '
        'specifications were not provided. Confirm electrical '
        'requirements and machine configuration with the manufacturer.'
    ),

    'accessory_note': (
        'Specific drilling tools, accessories and optional equipment '
        'were not included in the supplied specifications. Contact '
        'AG Equipment to confirm available tooling, attachments and '
        'machine configurations when requesting a quotation.'
    ),
},



'agm-x100408': {
    'name': 'AGM Machinery Trade-In Program',
    'model': 'AGM-X100408',
    'category': 'Machinery Trade-In Services',
    'badge': 'MACHINERY TRADE-IN PROGRAM',
    'image': 'images/p1.jpeg',

    'description': (
        'AG Equipment is your one-source machinery partner, dedicated '
        'to keeping your shop and production operations running smoothly. '
        'Our Machinery Trade-In Program provides an affordable and '
        'convenient way to upgrade your existing equipment. Whether you '
        'need newer machinery, greater functionality, increased capacity, '
        'or faster production, we accept trade-ins on your existing '
        'equipment. We evaluate and appraise your current machinery and '
        'provide credit towards the purchase of another machine. You '
        'simply pay the difference between the approved trade-in credit '
        'and the price of your selected equipment. You can also trade '
        'your existing machinery for newer, higher-quality used equipment. '
        'Contact our team today to have your equipment evaluated and '
        'discover your upgrade opportunities.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {'label': 'Product name', 'value': 'AGM Machinery Trade-In Program'},
                {'label': 'Model number', 'value': 'AGM-X100408'},
                {'label': 'Service type', 'value': 'Machinery Trade-In and Upgrade'},
                {'label': 'Provider', 'value': 'AG Equipment Company'},
                {'label': 'Equipment condition accepted', 'value': 'Subject to Evaluation and Appraisal'},
            ],
        },
        {
            'title': 'Trade-In Benefits',
            'items': [
                {'label': 'Equipment upgrade', 'value': 'Trade old machinery for newer equipment'},
                {'label': 'Improved functionality', 'value': 'Upgrade to equipment with additional capabilities'},
                {'label': 'Production improvement', 'value': 'Access bigger, better, or faster machinery'},
                {'label': 'Used equipment option', 'value': 'Trade for newer, better-quality used equipment'},
                {'label': 'Trade-in valuation', 'value': 'Equipment evaluation and appraisal'},
            ],
        },
        {
            'title': 'Trade-In Process',
            'items': [
                {'label': 'Step 1', 'value': 'Contact AG Equipment to discuss your trade-in'},
                {'label': 'Step 2', 'value': 'Submit your existing equipment for evaluation'},
                {'label': 'Step 3', 'value': 'Receive an appraisal and trade-in credit'},
                {'label': 'Step 4', 'value': 'Select your replacement equipment'},
                {'label': 'Step 5', 'value': 'Pay the difference after applying your trade-in credit'},
                {'label': 'Step 6', 'value': 'Complete your equipment upgrade'},
            ],
        },
        {
            'title': 'Available Upgrade Options',
            'items': [
                {'label': 'New machinery', 'value': 'Trade existing equipment towards new machinery'},
                {'label': 'Used machinery', 'value': 'Trade existing equipment towards newer used machinery'},
                {'label': 'Larger equipment', 'value': 'Upgrade to bigger machinery'},
                {'label': 'Advanced equipment', 'value': 'Upgrade to machinery with greater functionality'},
                {'label': 'Faster equipment', 'value': 'Upgrade to machinery with improved production capabilities'},
            ],
        },
    ],

    'standard_equipment': [
        'Professional Machinery Evaluation',
        'Equipment Appraisal',
        'Trade-In Credit Towards Replacement Machinery',
        'New Equipment Upgrade Options',
        'Newer and Better Used Equipment Options',
    ],

    'tooling_included': [],

    'safety_protections': [],

    'electrical_note': (
        'This listing represents a machinery trade-in service rather '
        'than a physical machine. Electrical requirements depend on '
        'the replacement equipment selected. Confirm machine-specific '
        'electrical requirements with AG Equipment.'
    ),

    'accessory_note': (
        'Trade-in value is determined following equipment evaluation '
        'and appraisal. The approved credit is applied towards the '
        'purchase of selected replacement machinery. The customer '
        'pays the difference between the approved trade-in credit '
        'and the replacement equipment price. Contact AG Equipment '
        'for evaluation, appraisal and available upgrade options.'
    ),
},



'ag-morbidelli-105': {
    'name': 'Morbidelli X100 Nesting CNC Machining Center',
    'model': 'AG-Morbidelli-105',
    'category': 'Nesting CNC Machining Center',
    'badge': 'ADVANCED NESTING CNC MACHINE',
    'image': 'images/p2.jpeg',

    'description': (
        'The Morbidelli X100 is a next-generation nesting CNC machining '
        'center designed to meet the growing demand for flexible '
        'manufacturing and batch-one production. Engineered to deliver '
        'an excellent price-performance ratio, high productivity and '
        'versatile machining capabilities, the machine is suitable for '
        'modern woodworking and panel processing operations. It features '
        'a 5x12 working table, ProSpace technology, a powerful routing '
        'unit, advanced drilling capabilities and flexible tool storage. '
        'Available in multiple configurations, including Stand Alone, '
        'Rake & Belt, Full Cell, and Full Cell with Auto Labeling. '
        'Installation is included, with FOB delivery options available '
        'from Duluth, Georgia or Carson, California.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {'label': 'Product name', 'value': 'Morbidelli X100 Nesting CNC Machining Center'},
                {'label': 'Model number', 'value': 'AG-Morbidelli-105'},
                {'label': 'Machine type', 'value': 'Nesting CNC Machining Center'},
                {'label': 'Manufacturer series', 'value': 'Morbidelli X100'},
                {'label': 'Application', 'value': 'Flexible and Batch-One Production'},
                {'label': 'Installation', 'value': 'Included'},
                {'label': 'FOB locations', 'value': 'Duluth, GA or Carson, CA'},
                {'label': 'Table configuration', 'value': '5x12 Table'},
            ],
        },
        {
            'title': 'Available Machine Configurations',
            'items': [
                {
                    'label': 'Stand Alone',
                    'value': '5x12 Table, ProSpace, 13 HP Router, F16VLL Drill, R12 Tool Storage, 8 Vacuum Zones, Two 300 m³/h Pumps and Rake',
                },
                {
                    'label': 'Rake & Belt',
                    'value': '5x12 Table, ProSpace, 13 HP Router, F16VLL Drill, R12 Tool Storage, 8 Vacuum Zones, Two 300 m³/h Pumps, Rake and Belt',
                },
                {
                    'label': 'Full Cell',
                    'value': '5x12 Table, ProSpace, 13 HP Router, F16VLL Drill, R12 Tool Storage, 8 Vacuum Zones, Two 300 m³/h Pumps and Full Cell',
                },
                {
                    'label': 'Full Cell & Auto Labeling',
                    'value': '5x12 Table, ProSpace, 13 HP Router, F16VLL Drill, R12 Tool Storage, 8 Vacuum Zones, Two 300 m³/h Pumps, Full Cell and Auto-Labeling',
                },
            ],
        },
        {
            'title': 'Working Areas',
            'items': [
                {'label': 'X-Y axes dimensions 1', 'value': '2556 x 1296 mm (100 x 51 inches)'},
                {'label': 'X-Y axes dimensions 2', 'value': '3756 x 1596 mm (147 x 62.8 inches)'},
                {'label': 'X-Y axes dimensions 3', 'value': '3756 x 1896 mm (147 x 74.6 inches)'},
                {'label': 'X-Y axes dimensions 4', 'value': '3156 x 2216 mm (124 x 87 inches)'},
                {'label': 'X-Y axes dimensions 5', 'value': '4356 x 2216 mm (171 x 87 inches)'},
                {'label': 'Z-axis panel passage', 'value': '150 mm (5.9 inches)'},
            ],
        },
        {
            'title': 'Axis Performance',
            'items': [
                {'label': 'Vectorial speed X-Y axes', 'value': '70 m/min (230 ft/min)'},
                {'label': 'Technology', 'value': 'ProSpace Version'},
            ],
        },
        {
            'title': 'Routing Unit',
            'items': [
                {'label': 'Routing motor power', 'value': 'Up to 15 kW (20.5 HP)'},
                {'label': 'Maximum rotation speed', 'value': '24,000 rpm'},
                {'label': 'Tool changer capacity', 'value': 'Up to 31 positions'},
                {'label': 'Router configuration', 'value': '3-4 Axis'},
            ],
        },
        {
            'title': 'Drilling Unit',
            'items': [
                {'label': 'Independent vertical spindles', 'value': 'Up to 16'},
                {'label': 'Independent horizontal spindles', 'value': 'Up to 8'},
                {'label': 'Maximum rotation speed', 'value': '8,000 rpm'},
                {'label': 'Integrated blades', 'value': 'Up to 2'},
            ],
        },
        {
            'title': 'Vacuum and Tooling System',
            'items': [
                {'label': 'Vacuum zones', 'value': '8'},
                {'label': 'Vacuum pumps', 'value': 'Two pumps'},
                {'label': 'Pump capacity', 'value': '300 m³/h each'},
                {'label': 'Tool storage', 'value': 'R12 Tool Storage'},
                {'label': 'Drilling system', 'value': 'F16VLL Drill'},
            ],
        },
        {
            'title': 'Installation and Delivery',
            'items': [
                {'label': 'Installation', 'value': 'Included'},
                {'label': 'FOB location 1', 'value': 'Duluth, Georgia, USA'},
                {'label': 'FOB location 2', 'value': 'Carson, California, USA'},
            ],
        },
    ],

    'standard_equipment': [
        '5x12 Working Table',
        'ProSpace Technology',
        '13 HP Router',
        'F16VLL Drilling Unit',
        'R12 Tool Storage',
        '8 Vacuum Zones',
        'Two 300 m³/h Vacuum Pumps',
        'Rake System',
        'Up to 31 Tool Changer Positions',
        'Up to 16 Independent Vertical Spindles',
        'Up to 8 Independent Horizontal Spindles',
        'Installation Included',
    ],

    'tooling_included': [
        'R12 Tool Storage System',
        'F16VLL Drilling Unit',
        'Up to 31 Tool Changer Positions',
        'Integrated Blades (Up to 2)',
    ],

    'safety_protections': [],

    'electrical_note': (
        'The routing unit is rated at up to 15 kW (20.5 HP), while '
        'the supplied configuration information specifies a 13 HP '
        'router. These figures are retained as provided and may '
        'represent different routing configurations. Confirm the '
        'exact installed motor rating, voltage, frequency, phase '
        'and electrical requirements with AG Equipment before ordering.'
    ),

    'accessory_note': (
        'The Morbidelli X100 is available in four configurations: '
        'Stand Alone, Rake & Belt, Full Cell, and Full Cell & Auto '
        'Labeling. Equipment and accessories vary by configuration. '
        'Installation is included. FOB delivery is available from '
        'Duluth, GA or Carson, CA. Contact AG Equipment to confirm '
        'the selected configuration, pricing, availability and '
        'installation arrangements.'
    ),
},



'agm-dmc-sd-60': {
    'name': 'AGM DMC SD 60 Wide Belt Sander',
    'model': 'AGM-DMC-SD-60',
    'category': 'Heavy-Duty Wide Belt Sander',
    'badge': 'INDUSTRIAL WIDE BELT SANDER',
    'image': 'images/p4.jpeg',

    'description': (
        'The AGM DMC SD 60 is a versatile, heavy-duty wide belt sander '
        'engineered for precision calibration and high-quality finishing '
        'of solid timber, veneered panels and painted materials. Available '
        'in working widths of 1100 mm and 1350 mm, the machine offers '
        'single-head, twin-head (M2) and triple-head (M3) configurations. '
        'Its flexible roller and combination roller/pad head sequences '
        'allow operators to achieve two or three different grit finishes '
        'in a single pass. With rubber-coated and grooved steel contact '
        'rollers, the SD 60 delivers excellent versatility for demanding '
        'industrial sanding applications. For heavy-duty calibration, '
        'an optional HPL planning head featuring a spiral knife block '
        'is available.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {'label': 'Product name', 'value': 'AGM DMC SD 60 Wide Belt Sander'},
                {'label': 'Model', 'value': 'AGM DMC SD 60'},
                {'label': 'Machine type', 'value': 'Heavy-Duty Wide Belt Sander'},
                {'label': 'Manufacturer series', 'value': 'DMC SD 60'},
                {'label': 'Applications', 'value': 'Calibration and Surface Finishing'},
                {'label': 'Power supply', 'value': '3 Phase'},
                {'label': 'Motor', 'value': 'Various Motor Configurations'},
            ],
        },
        {
            'title': 'Machine Configurations',
            'items': [
                {'label': 'Single-head configuration', 'value': 'Single Sanding Head'},
                {'label': 'M2 configuration', 'value': 'Twin-Head Sanding Configuration'},
                {'label': 'M3 configuration', 'value': 'Triple-Head Sanding Configuration'},
                {'label': 'Head type', 'value': 'Roller / Combination (Roller & Pad)'},
                {'label': 'Sanding sequences', 'value': 'Two or Three Grit Sizes in a Single Pass'},
            ],
        },
        {
            'title': 'Working Capacity',
            'items': [
                {'label': 'Working width option 1', 'value': '1100 mm'},
                {'label': 'Working width option 2', 'value': '1350 mm'},
                {'label': 'Minimum working thickness', 'value': '4 mm'},
                {'label': 'Maximum working thickness', 'value': '170 mm'},
                {'label': 'Working thickness range', 'value': '4 - 170 mm'},
            ],
        },
        {
            'title': 'Contact Roller Specifications',
            'items': [
                {'label': 'Contact roller diameter', 'value': '120 - 320 mm'},
                {'label': 'Roller material option 1', 'value': 'Rubber-Coated'},
                {'label': 'Roller material option 2', 'value': 'Grooved Steel'},
                {'label': 'Roller types', 'value': 'Rubber or Steel'},
            ],
        },
        {
            'title': 'Sanding System',
            'items': [
                {'label': 'Sanding belt length', 'value': '2150 mm'},
                {'label': 'Feed belt speed option 1', 'value': '4.5 m/min'},
                {'label': 'Feed belt speed option 2', 'value': '9 m/min'},
                {'label': 'Finishing capability', 'value': 'Two or Three Grit Sizes in One Pass'},
                {'label': 'Head sequences', 'value': 'Roller and Combination Roller/Pad'},
            ],
        },
        {
            'title': 'Special Features and Options',
            'items': [
                {'label': 'HPL planning head', 'value': 'Available as an Option'},
                {'label': 'Planning head technology', 'value': 'Spiral Knife Block'},
                {'label': 'Post-planning finishing', 'value': 'One or Two Additional Grits'},
                {'label': 'Finishing option packs', 'value': 'Three Pre-Configured Option Packs'},
                {'label': 'Calibration capability', 'value': 'Heavy-Duty Calibration Operations'},
            ],
        },
        {
            'title': 'Supported Materials',
            'items': [
                {'label': 'Material 1', 'value': 'Solid Timber'},
                {'label': 'Material 2', 'value': 'Veneered Panels'},
                {'label': 'Material 3', 'value': 'Painted Materials'},
            ],
        },
    ],

    'standard_equipment': [
        'Heavy-Duty Wide Belt Sanding System',
        'Roller / Combination Roller and Pad Head Options',
        '1100 mm or 1350 mm Working Width Options',
        'Single, Twin-Head (M2) or Triple-Head (M3) Configurations',
        'Rubber-Coated or Grooved Steel Contact Rollers',
        '2150 mm Sanding Belt Length',
        'Variable Feed Belt Speed Options',
        'Three Pre-Configured Finishing Option Packs',
        '3-Phase Power System',
    ],

    'tooling_included': [
        'Roller Sanding Heads',
        'Combination Roller and Pad Heads',
        'Rubber-Coated Contact Roller Options',
        'Grooved Steel Contact Roller Options',
    ],

    'safety_protections': [],

    'electrical_note': (
        'The AGM DMC SD 60 operates on a three-phase power supply. '
        'Specific motor ratings, voltage, frequency, current and '
        'connected load depend on the selected machine configuration. '
        'Contact AG Equipment to confirm the exact electrical '
        'requirements before installation.'
    ),

    'accessory_note': (
        'The AGM DMC SD 60 offers multiple head configurations, '
        'contact roller options and finishing arrangements. An optional '
        'HPL planning head with a spiral knife block is available for '
        'heavy-duty calibration operations. Three pre-configured '
        'finishing option packs are available for solid timber, '
        'veneered panels and painted materials. Contact AG Equipment '
        'for detailed configuration options, pricing or to arrange '
        'a working demonstration.'
    ),
},


'agm-area-5-axis-cnc': {
    'name': 'AGM AREA 5-Axis CNC Timber Construction Machine',
    'model': 'AGM-AREA-5-AXIS-CNC',
    'category': '5-Axis CNC Timber Machining Center',
    'badge': 'ADVANCED 5-AXIS CNC TIMBER MACHINING',
    'image': 'images/p7.jpeg',

    'description': (
        'The AGM AREA is an advanced 5-axis CNC machining center '
        'specifically designed for the production of cross-laminated '
        'timber (CLT) housing panels and large structural timber '
        'elements. Featuring a mobile gantry structure and modular '
        'machine configuration, it processes walls, floors, straight '
        'and curved structural beams, insulating panels and caravan '
        'wall panels. The machine accommodates exceptionally large '
        'timber elements up to 4.5 metres wide and 50 metres long. '
        'Its 5-axis routing head supports complex machining operations, '
        'including the processing of thick structural elements. '
        'Combined with Maestro Beam & Wall software, automatic BTL '
        'program generation and 3D production simulation, the AGM AREA '
        'delivers flexible machining, precise production planning and '
        'efficient timber construction manufacturing.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {'label': 'Product name', 'value': 'AGM AREA 5-Axis CNC Machine'},
                {'label': 'Model', 'value': 'AGM AREA'},
                {'label': 'Machine type', 'value': '5-Axis CNC Timber Machining Center'},
                {'label': 'Primary application', 'value': 'CLT Housing Panel Production'},
                {'label': 'Machine structure', 'value': 'Mobile Gantry Structure'},
                {'label': 'Machine configuration', 'value': 'Modular Composition'},
                {'label': 'Routing system', 'value': '5-Axis Routing Head'},
            ],
        },
        {
            'title': 'Machining Capacity',
            'items': [
                {'label': 'Maximum working width', 'value': '4.5 metres'},
                {'label': 'Maximum working length', 'value': '50 metres'},
                {'label': 'Maximum element dimensions', 'value': '4.5 m Wide x 50 m Long'},
                {'label': 'Machining capability', 'value': 'Large Timber Construction Elements'},
                {'label': 'Processing technology', 'value': '5-Axis CNC Routing'},
            ],
        },
        {
            'title': 'Supported Applications',
            'items': [
                {'label': 'Application 1', 'value': 'Cross-Laminated Timber (CLT) Walls'},
                {'label': 'Application 2', 'value': 'CLT Floors'},
                {'label': 'Application 3', 'value': 'Curved Structural Beams'},
                {'label': 'Application 4', 'value': 'Straight Structural Beams'},
                {'label': 'Application 5', 'value': 'Insulating Panels'},
                {'label': 'Application 6', 'value': 'Caravan Wall Panels'},
                {'label': 'Additional capability', 'value': 'Machining of Thick Structural Elements'},
            ],
        },
        {
            'title': 'Worktable and Loading System',
            'items': [
                {'label': 'Worktable access', 'value': 'Easy Access Design'},
                {'label': 'Loading system', 'value': 'Sliding Tracks'},
                {'label': 'Track design', 'value': 'Low Vertical Profile'},
                {'label': 'Machine footprint', 'value': 'Reduced Footprint'},
                {'label': 'Loading advantage', 'value': 'Effortless Loading of Large Timber Elements'},
            ],
        },
        {
            'title': 'Maestro Beam & Wall Software',
            'items': [
                {'label': 'Software', 'value': 'Maestro Beam & Wall'},
                {'label': 'Primary function', 'value': 'Timber Construction Programming'},
                {'label': 'Automatic programming', 'value': 'Automatic Machine Program Generation'},
                {'label': 'Supported standard', 'value': 'BTL Format'},
                {'label': 'File compatibility', 'value': 'Import of Other File Formats'},
                {'label': 'Production planning', 'value': 'Automated CNC Program Generation'},
            ],
        },
        {
            'title': 'Simulation and Production Control',
            'items': [
                {'label': 'Simulation system', 'value': '3D Simulation Station'},
                {'label': 'Collision management', 'value': 'Collision Risk Prevention'},
                {'label': 'Production time calculation', 'value': 'Precise Production Time Estimation'},
                {'label': 'Simulation capability', 'value': '3D Machining Simulation'},
                {'label': 'Production planning', 'value': 'Improved Production Planning and Efficiency'},
            ],
        },
        {
            'title': 'Key Advantages',
            'items': [
                {'label': 'Flexible machining', 'value': 'Multiple Timber Construction Applications'},
                {'label': 'Large-format processing', 'value': 'Up to 4.5 m Wide and 50 m Long'},
                {'label': 'Advanced machining', 'value': '5-Axis Routing Operations'},
                {'label': 'Easy material handling', 'value': 'Accessible Worktable and Sliding Tracks'},
                {'label': 'Automated programming', 'value': 'BTL-Based CNC Program Generation'},
                {'label': 'Collision prevention', 'value': '3D Simulation-Based Collision Management'},
                {'label': 'Production accuracy', 'value': 'Precise Production Time Calculation'},
            ],
        },
    ],

    'standard_equipment': [
        'Mobile Gantry Machine Structure',
        'Modular Machine Composition',
        '5-Axis Routing Head',
        'Large-Format Timber Processing Capability',
        'Sliding Track Loading System',
        'Low-Profile Worktable Access',
        'Maestro Beam & Wall Software',
        'BTL-Based Automatic CNC Programming',
        '3D Production Simulation Station',
    ],

    'tooling_included': [
        '5-Axis CNC Routing Head',
        'Advanced Timber Machining System',
    ],

    'safety_protections': [
        '3D Simulation-Based Collision Risk Prevention',
    ],

    'electrical_note': (
        'Detailed electrical specifications, including installed '
        'motor power, voltage, frequency, current and phase, were '
        'not included in the supplied product information. Contact '
        'AG Equipment to confirm the electrical requirements for '
        'the selected machine configuration.'
    ),

    'accessory_note': (
        'The AGM AREA supports large-format timber construction '
        'machining and is equipped with Maestro Beam & Wall software '
        'for automated programming from BTL files and other supported '
        'formats. Its 3D simulation station assists with collision '
        'prevention and production time estimation. Contact AG Equipment '
        'for detailed machine configurations, available accessories, '
        'pricing and a technical demonstration.'
    ),
},



'ag-p30': {
    'name': 'AG Celaschi P30 Automatic Double-End Tenoner',
    'model': 'AG-P30',
    'category': 'Industrial Woodworking Machine',
    'badge': 'INDUSTRIAL WOODWORKING MACHINE',
    'image': 'images/baby17.jpeg',

    'description': (
        'The AG Celaschi P30 is an automatic double-end tenoner and '
        'profiling machine designed for high-quality squaring, '
        'profiling and grooving operations on wood-based panels and '
        'solid wood components. Positioned as an entry-level industrial '
        'solution, it offers the processing accuracy and reliability '
        'associated with high-performance double-end tenoners while '
        'maintaining an excellent price-quality ratio. The machine is '
        'offered in a standard configuration for squaring and profiling '
        'without chipping, as well as performing pass-through and blind '
        'grooves on different material types. It is suitable for '
        'furniture, doors, panels, tables and other woodworking '
        'components. Compatible material applications include veneered '
        'panels, solid wood, PVC and composite materials. The AG P30 '
        'features the Eye-M Prime operator console and Maestro Active '
        'Square software for intuitive machine management and operation.'
    ),

    'specification_groups': [
        {
            'title': 'General Information',
            'items': [
                {'label': 'Product name', 'value': 'AG Celaschi P30 Automatic Double-End Tenoner'},
                {'label': 'Model / SKU', 'value': 'AG-P30'},
                {'label': 'Machine type', 'value': 'Automatic Double-End Tenoner and Profiling Machine'},
                {'label': 'Product category', 'value': 'Industrial Woodworking Machine'},
                {'label': 'Machine classification', 'value': 'Entry-Level Industrial Solution'},
                {'label': 'Primary application', 'value': 'Squaring, Profiling and Grooving'},
            ],
        },
        {
            'title': 'Processing Capabilities',
            'items': [
                {'label': 'Squaring', 'value': 'High-Precision Panel Squaring'},
                {'label': 'Profiling', 'value': 'Profiling Without Chipping'},
                {'label': 'Grooving operations', 'value': 'Pass-Through and Blind Grooves'},
                {'label': 'Processing accuracy', 'value': 'High-Quality Precision Processing'},
                {'label': 'Material processing', 'value': 'Wood-Based Panels and Solid Wood Components'},
            ],
        },
        {
            'title': 'Control & Operation',
            'items': [
                {'label': 'Machine operation', 'value': 'Automatic'},
                {'label': 'Operator console', 'value': 'Eye-M Prime'},
                {'label': 'Control software', 'value': 'Maestro Active Square'},
                {'label': 'Machine management', 'value': 'Intuitive Software-Based Machine Management'},
            ],
        },
        {
            'title': 'Compatible Materials',
            'items': [
                {'label': 'Veneered panels', 'value': 'Supported'},
                {'label': 'Solid wood', 'value': 'Supported'},
                {'label': 'PVC', 'value': 'Supported'},
                {'label': 'Composite materials', 'value': 'Supported'},
                {'label': 'Wood-based panels', 'value': 'Supported'},
            ],
        },
        {
            'title': 'Industrial Applications',
            'items': [
                {'label': 'Furniture manufacturing', 'value': 'Furniture Components and Panels'},
                {'label': 'Door manufacturing', 'value': 'Door Components'},
                {'label': 'Panel processing', 'value': 'Panel Squaring and Profiling'},
                {'label': 'Table manufacturing', 'value': 'Table Components'},
                {'label': 'Other applications', 'value': 'General Woodworking Components'},
            ],
        },
    ],

    'standard_equipment': [
        'Automatic Double-End Tenoner Configuration',
        'Standard Squaring and Profiling Configuration',
        'Pass-Through Grooving Capability',
        'Blind Grooving Capability',
        'Eye-M Prime Operator Console',
        'Maestro Active Square Control Software',
    ],

    'tooling_included': [],

    'safety_protections': [],

    'electrical_note': (
        'Detailed electrical specifications, including installed power, '
        'voltage, frequency, phase requirements and motor configuration, '
        'were not included in the supplied product information. Confirm '
        'the electrical requirements with AG Equipment before installation.'
    ),

    'accessory_note': (
        'Specific cutting tools, profiling heads, grooving tools and '
        'optional accessories were not specified. Contact AG Equipment '
        'to confirm available tooling configurations, processing options '
        'and accessories for the intended woodworking applications.'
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

            # Ensure SKU is always available in the template
            'sku': (
                product.get('sku')
                or product.get('model')
                or slug.upper()
            ),

            # Flatten specification groups
            'specs': specs,

            # Standard equipment displayed as features
            'features': product.get('standard_equipment', []),
        }

        image_url = request.build_absolute_uri(static(product_data.get('image', '')))
        product_schema = {
             "@context": "https://schema.org",
             "@type": "Product",
             "name": product_data.get("name"),
             "image": [image_url],
             "description": product_data.get("description"),
             "sku": product_data.get("sku") or slug.upper(),
             "mpn": product_data.get("model"),
             "brand": {
                  "@type": "Brand",
                  "name": "AG Equipment"
                  },
             "offers": {
                 "@type": "Offer",
                 "url": request.build_absolute_uri(),
                 "priceCurrency": "USD",
                 "price": "0.0",
                 "availability": "https://schema.org/InStock",
                 "itemCondition": "https://schema.org/NewCondition"
              }     
        }
        product_schema_json = json.dumps(product_schema).replace("<", "\\u003C")

        return render(
            request,
            'details.html',
            {
                'product': product_data,
                'slug': slug,
                'product_schema_json': product_schema_json,
            }
        )

    except Http404:
        raise

    except Exception:
        logger.exception(
            "Product detail error for slug: %s", slug
        )
        raise
