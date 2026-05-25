from selenium.webdriver.support.ui import WebDriverWait

from pages.object_manager import ObjectManagerPage
from pages.field_page import FieldPage
from pages.relationship_page import RelationshipFieldPage
from pages.record_page import RecordPage


def test_object_creation(loggedInDriver,request):
    driver = loggedInDriver

    object_name = request.config.getoption("--objectname") or "TestObject"
    plural_name = request.config.getoption("--pluralname") or "TestObjects"
    tab_style = request.config.getoption("--tabstyle") or "Bell"

    wait = WebDriverWait(driver, 20)

    object_manager = ObjectManagerPage(driver)
    object_manager.create_object(object_name, plural_name, tab_style)


def test_field_creation(loggedInDriver,request):
    driver = loggedInDriver
    
    object_name = request.config.getoption("--objectname") or "TestObject"
    field_name = request.config.getoption("--fieldname") or "TestField"
    field_type = request.config.getoption("--fieldtype") or "Text"
    length = request.config.getoption("--length") or "50"
    decimal = request.config.getoption("--decimal") or "2"
    picklist_values = request.config.getoption("--picklistvalues") or "none"

    field_page = FieldPage(driver)
    field_page.create_field(object_name, field_name, field_type, length, decimal, picklist_values)

def test_relationship_field_creation(loggedInDriver,request):
    driver = loggedInDriver
    object_name = request.config.getoption("--objectname") or "TestObject"
    field_name = request.config.getoption("--fieldname") or "RelatedTestObject"
    field_type = request.config.getoption("--fieldtype") or "Lookup Relationship"
    related_object = request.config.getoption("--relatedobject") or "Account"   

    relationship_page = RelationshipFieldPage(driver)
    relationship_page.create_relationship_field(object_name, field_name, field_type, related_object)

def test_record_creation(loggedInDriver,request):
    driver = loggedInDriver

    plural_name= request.config.getoption("--pluralname") or "TestObjects"
    record_name = request.config.getoption("--recordname") or "TestRecord"

    record_page = RecordPage(driver)
    record_page.create_record(plural_name, record_name)


def test_object_search(loggedInDriver,request):
    driver = loggedInDriver
    object_name = request.config.getoption("--objectname") or "TestObject"

    object_manager = ObjectManagerPage(driver)
    object_manager.search_object(object_name)

