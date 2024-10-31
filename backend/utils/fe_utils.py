import json

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def convert_json_to_opps_list(opp_json):
    opps_list = [{"name": value["value_area"], "opportunities": value["opportunities_identified"]} for value in opp_json.values()]
    # with open("./jsons/output/opportunities.json", "w") as f3:
    #     json.dump(opps_list, f3)

    return opps_list

def convert_apps_list_json(selected_apps_list):
    
    result = {str(i+1): selected_apps_list[i] for i in range(len(selected_apps_list))}

    return result


def extract_and_flatten_strategy_op(nested_dict):
    """
    Extract lists at each key, extract dictionaries inside each list,
    arrange them inside a dictionary, and add a unique code to each of them.
    
    Args:
    nested_dict (dict): The nested dictionary to process.
    
    Returns:
    dict: A dictionary with unique IDs as keys and extracted dictionaries as values.
    """
    result = {}
    unique_id = 1

    def add_unique_id(item):
        nonlocal unique_id
        if isinstance(item, dict):
            item['id'] = unique_id
            unique_id += 1
            return item
        return None

    def process_dict(d):
        for key, value_list in d.items():
            if isinstance(value_list, list):
                for item in value_list:
                    if isinstance(item, dict):
                        processed_item = add_unique_id(item)
                        if processed_item:
                            result[processed_item['id']] = processed_item

    process_dict(nested_dict)
    return result

def convert_ai_use_json_list(input_list):
    converted_list = []
    
    for input_json in input_list:
        # Extract risks dictionary for easier access
        risks = input_json.get('risks', {})
        
        converted_json = {
            "name": input_json.get('value_area_name'),
            "applicationTypes": input_json.get('category_name'),
            "horizon": input_json.get('ai_use_class')+ " " +input_json.get('horizonClassification'),
            "infoExposure": risks.get('infoExposure'),
            "dataSensitivity": risks.get('infoSensitivity'),
            "complexityOfUsage": input_json.get('riskComplexity'),
            "riskRating": risks.get('riskRating'),
            "description":input_json.get('description'),
            "reasoning": [risks.get('reasoning')] if risks.get('reasoning') else [],
            "level_of_specialisation_interactionact":risks.get('level_of_specialisation_interaction'),
            "app_operation":risks.get('app_operation'),
        }
        
        converted_list.append(converted_json)
    return converted_list

def depth_first_search(d, result=None):
    if result is None:
        result = {}
    for key, value in d.items():
        if isinstance(value, dict):
            nested_result = depth_first_search(value)
            if nested_result:
                result.update(nested_result)
        else:
            result[key] = value
    return result

def extract_last_dicts(d):
    result = {}
    for key, value in d.items():
        if isinstance(value, dict):
            last_dict = depth_first_search(value)
            result[key] = last_dict
    return result


def nested_dict_to_dict(apps_dict):
    # Extract last dictionaries
    last_dicts = extract_last_dicts(apps_dict)
    
    # Combine all apps into a single dictionary
    all_apps = {}
    app_counter = 1
    for key in last_dicts:
        all_apps[str(app_counter)] = last_dicts[key]
        app_counter += 1

    return all_apps

def transform_tech_reasoning_json(user_id, input_data, question_data):

    if input_data is None:
        return

    transformed_data = []
    
    for _, item in input_data.items():
        transformed_item = {
            "title": f"{item['new_app_name']} - {item['category_name']}",
            "description": item['description'] if 'description' in item else '',
            "defaultInfo": [
                {
                    "icon": "🧹",
                    "title": "Linked AI Value",
                    "options": [
                        {"value": item['value_area_name'], "selected": True}
                    ]
                },
                {
                    "icon": "📊",
                    "title": "AI Responsiible Use",
                    "options": [
                        {"value": "Everyday use", "selected": item['ai_use_class'] == "Everyday use"},
                        {"value": "Augmentation", "selected": item['ai_use_class'] == "Augmentation"},
                        {"value": "Transformation", "selected": item['ai_use_class'] == "Transformation"}
                    ]
                },
                {
                    "icon": "🔒",
                    "title": "Quadrant Mapping",
                    "options": [
                        {"value": "Quadrant-1", "selected": item['ai_enablement_quadrant'] == "Quadrant 1"},
                        {"value": "Quadrant-2", "selected": item['ai_enablement_quadrant'] == "Quadrant 2"},
                        {"value": "Quadrant-3", "selected": item['ai_enablement_quadrant'] == "Quadrant 3"},
                        {"value": "Quadrant-4", "selected": item['ai_enablement_quadrant'] == "Quadrant 4"}
                    ]
                }
            ],
            "quadrant_reasoning": item['quadrant_reasoning'] if 'quadrant_reasoning' in item else '',
            "questions":question_data
        }
        transformed_data.append(transformed_item)
    
    return  transformed_data


def convert_final_result(nested_dict):
    """
    Convert a dictionary of dictionaries into a list of dictionaries where the primary key becomes another key inside the inner dictionary.
    
    Args:
    nested_dict (dict): The nested dictionary to convert.
    
    Returns:
    list: A list of dictionaries with the primary key included as an inner key.
    """
    result = []

    for primary_key, inner_dict in nested_dict.items():
        if isinstance(inner_dict, dict):
            inner_dict['id'] = primary_key
            result.append(inner_dict)

    return result



def create_the_ppt(prs, template_path, data = None):
    # prs = Presentation(template_path)

    # ======================================== slide_1 ================================================== table
    app_list = list(data.items())
    for i in range(0, len(app_list), 3):
        
        others = prs.slide_masters[2].slide_layouts[4] 
        slide = prs.slides.add_slide(others)
        subheading = slide.placeholders[13]
        subheading.text = ''

        
        title = slide.shapes.title
        title.text = 'AI App Names and Descriptions'
        
        # Remove all shapes except for the title and subtitle
        for shape in slide.shapes:
            if not shape.has_text_frame or shape == slide.shapes.title or shape == slide.placeholders[13]:
                continue
            sp = shape._element
            sp.getparent().remove(sp)
        
        rows = min(3, len(app_list) - i) + 1  # Number of apps in this table + header row
        cols = 2
        left = Inches(0.755)
        top = Inches(2.3)
        width = Inches(17.5)
        height = Inches(1.2)
        
        table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
        table = table_shape.table
        
        # Set column widths
        table.columns[0].width = Inches(3.75)
        table.columns[1].width = Inches(13.25)
        
        # Set table headers
        table.cell(0, 0).text = 'App Name'
        table.cell(0, 1).text = 'Description'
        
        # Add data to the table
        for j in range(min(3, len(app_list) - i)):
            app_id, app_data = app_list[i + j]
            table.cell(j + 1, 0).text = app_data['new_app_name']
            table.cell(j + 1, 1).text = app_data['description']
            
    # ======================================== slide_2 ================================================== 
    # Add slides with tables for each application (up to 5 rows per table)
    app_list = list(data.items())
    for i in range(0, len(app_list), 5):
        others = prs.slide_masters[2].slide_layouts[4] 
        slide = prs.slides.add_slide(others)
        title = slide.shapes.title
        title.text = "AI Applications Summary"
        subheading = slide.placeholders[13]
        subheading.text = 'Short summary of applications discussed and finalised throughout the tool'

        
        # Remove all shapes except for the title and subtitle
        for shape in slide.shapes:
            if not shape.has_text_frame or shape == slide.shapes.title or shape == slide.placeholders[13]:
                continue
            sp = shape._element
            sp.getparent().remove(sp)
        
        rows = min(5, len(app_list) - i) * 2 + 1  # Number of apps in this table * 2 (for Class and Reasoning) + header row  # Number of apps in this table + header row
        cols = 5
        left = Inches(0.775)
        top = Inches(1.9)
        width = Inches(17.5)
        height = Inches(1.2)
        
        table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
        table = table_shape.table
        
        # Set column widths
        table.columns[0].width = Inches(1.5)
        table.columns[1].width = Inches(3.55)
        table.columns[2].width = Inches(3.55)
        table.columns[3].width = Inches(3.55)
        table.columns[4].width = Inches(3.55)
        
        # Set table headers
        table.cell(0, 0).text = 'Sr. No.'
        table.cell(0, 1).text = 'App Name'
        table.cell(0, 2).text = 'Linked AI Value'
        table.cell(0, 3).text = 'AI Responsible Use'
        table.cell(0, 4).text = 'AI Tech Enablement'
        
        # Add data to the table
        for j in range(min(5, len(app_list) - i)):
            app_id, app_data = app_list[i + j]
            # Class row
            table.cell(j * 2 + 1, 0).text = str(app_id)
            table.cell(j * 2 + 1, 1).text = app_data['new_app_name']
            table.cell(j * 2 + 1, 2).text = app_data['value_area_name']
            table.cell(j * 2 + 1, 3).text = app_data['ai_use_class']
            table.cell(j * 2 + 1, 4).text = app_data['enablement_route']
            # Reasoning row
            table.cell(j * 2 + 2, 2).text = "" #app_data['description']
            table.cell(j * 2 + 2, 3).text = app_data['category_name']
            table.cell(j * 2 + 2, 4).text = app_data['ai_enablement_quadrant']


    # ======================================== slide_2 ==================================================
    divider_slide_layout = prs.slide_masters[0].slide_layouts[2] 
    slide = prs.slides.add_slide(divider_slide_layout)
    title = slide.placeholders[14]
    title.text = "Thank You"
    
    title_text_frame = title.text_frame
    title_text_frame.text = "Thank You"
    title_text_frame.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)

    # prs.save(f'MORI_tool_recommendations.pptx')