import os
import json
from langchain.prompts import PromptTemplate

import utils.gpt_utils as gut
import utils.segment_prompts as sp 
import utils.fe_utils as fut


m, j = gut.initialize_gpt_models()
sp = sp.sp

def load_business_context(User_id):
    business_context, business_context_status_code, business_context_error_message = read_from_json(f"./jsons/{User_id}/input/", "business_context.json")

    sp["business_context"] = business_context
    # with open("./jsons/input/business_context.json", "r") as fp:
    #     business_context = json.load(fp)

    return business_context

# ============ format model outputs ===================

def format_gpt_output(previous_output, expected_sample_op, special_instruction = ""):
    
    format_prompt = PromptTemplate.from_template(sp["4"]["get_format_prompt"]).format(special_instruction = special_instruction, 
                                                                    previous_output = previous_output, 
                                                                    expected_sample_op = expected_sample_op
                                                                    )
    
    output = gut.get_gpt_model_response(format_prompt, m, j)

    return output  
    
def get_seg1_p1_value_areas(business_context):
    # business_context = load_business_context()
    p1_1_v = PromptTemplate.from_template(sp["1"]["get_value_areas"]).format(persona = business_context["businessContext"]["persona"], 
                                                                    businessVertical = business_context["businessContext"]["businessVertical"], 
                                                                    business_context = business_context,
                                                                    value_areas = sp["1"]["value_areas"]
                                                                    )
    
    va = gut.get_gpt_model_response(p1_1_v, m, j)

    # with open("./jsons/gpt_output/suggested_va.json", "w") as f:
    #     json.dump(va, f)
    # print(va)
    return va

def filter_suggestion_output(va, s_out_template):
    
    # with open("./jsons/gpt_output/suggested_va.json", "r") as f:
    #     va = json.load(f)

    # with open("./jsons/output/suggestion_output_template.json", "r") as f2:
    #     s_out_template = json.load(f2)
    
    # Update the recommended key based on va data
    for item in s_out_template:
        item["recommended"] = False
        if item["text"] in va["strategy_linked_value_areas"]:
            item["recommended"] = True

    # # Save the updated output data
    # with open("./jsons/output/suggestion_output.json", "w") as f2:
    #     json.dump(s_out, f2)
    
    
    return s_out_template

def filter_suggestion_input(suggestions_json):

    # with open("./jsons/input/suggestion_input.json","r") as f1:
    #     suggestions_json = json.load(f1)

    value_areas = sp["1"]["value_areas"]
    # print(value_areas)
    # Extract value_area and answered_examples into a new JSON structure
    value_area_with_examples = []
    for item in suggestions_json["message"]:
        desc = value_areas[f'{item["value_area"]}']["Description"]
        # print(desc)
        v = {
            "value_area": item["value_area"],
            "answered_examples": item["answered_examples"],
            "description" : f'{desc}'
            }
        value_area_with_examples.append(v)

    return value_area_with_examples

def get_opportunities_gpt(business_context, value_area_with_examples):
    

    p1_2_o = PromptTemplate.from_template(sp["1"]["get_opportunities"]).format(persona = business_context["businessContext"]["persona"], 
                                                                    businessVertical = business_context["businessContext"]["businessVertical"], 
                                                                    value_area_with_examples = value_area_with_examples,
                                                                    businessContext = business_context["businessContext"],
                                                                    example_opps = sp["1"]["example_opps"]
                                                                    )
    opps = gut.get_gpt_model_response(p1_2_o, m, j)
    # with open("./jsons/gpt_output/opportunities.json", "w") as f:
    #     json.dump(opps, f)
    
    
    
    return opps



def get_ai_applications(business_context, opps):

    # business_context = load_business_context()
    # with open("./jsons/gpt_output/opportunities.json", "r") as f2:
    #     opps_json = json.load(f2)

    # with open("./jsons/gpt_output/ai_use_1.json", "w") as f2:
    #     json.dump(ai_use_1,f2)
    # formatted_ai_use_1 = format_gpt_output(ai_use_1, sp["2"]["sample_ai_use_op"])


    ai_use_apps = {}
    for k, v in opps.items():

        p2_1_a = PromptTemplate.from_template(sp["2"]["get_horizon"]).format(business_context = business_context, 
                                                                        opp_output = v, 
                                                                        responsible_use_guidelines = sp["2"]["responsible_use_guidelines"],
                                                                        sample_ai_use_op = sp["2"]["sample_ai_use_op"]
                                                                        )

        ai_use_1 = gut.get_gpt_model_response(p2_1_a, m, j)
        print(len(str(ai_use_1)), "#"*10)

        ai_use_apps.update({k : ai_use_1["applications"]})
        print(ai_use_apps)

    return ai_use_apps

def get_ai_use(business_context, apps_json):

    raw_ai_use = {}
    ai_use_final = {}
    ai_use_final_list = []
    ordered_apps = {}
    for k, v in apps_json.items():
        
        p2_2_id = PromptTemplate.from_template(sp["2"]["get_risks"]).format(ai_use_applications = v, 
                                                                        info_exposure_vs_sensitivity_rating =  sp["2"]["info_exposure_vs_sensitivity_rating"],
                                                                        complexity_of_use_vs_type_of_application = sp["2"]["complexity_of_use_vs_type_of_application"],
                                                                        sample_ai_use_op_2 = sp["2"]["sample_ai_use_op_2_2"]
                                                                        )


        ai_use_2 = gut.get_gpt_model_response(p2_2_id, m, j)
        raw_ai_use.update({k : ai_use_2})

        # formatted_ai_use_2 = format_gpt_output(ai_use_2, sp["2"]["sample_ai_use_op_2"])
        # ai_use_final.update({k : formatted_ai_use_2["applications"]})
        ai_use_final.update({k : ai_use_2["applications"]})
        
        v.update(ai_use_2["applications"][0])
        ordered_apps.update({k : v})
        # convert gpt output into front end specific json
        # ai_use_for_fe = fut.convert_ai_use_json_list(formatted_ai_use_2["applications"])
        ai_use_for_fe = fut.convert_ai_use_json_list(ai_use_2["applications"])

        ai_use_final_list.extend(ai_use_for_fe)


    # with open("./jsons/gpt_output/ai_use.json", "w") as f3:
    #     json.dump(ai_use_final,f3)

    
    # with open("./jsons/output/ai_use.json", "w") as f4:
    #     json.dump(ai_use_for_fe,f4)

    return raw_ai_use, ai_use_final, ai_use_final_list, ordered_apps

def get_tech_quadrant(ai_use_json_gpt):

    tech_quad = {}
    for k, v in ai_use_json_gpt.items():

        p_3_1_q = PromptTemplate.from_template(sp["3"]["get_quad"]).format( application = v , 
                                                                        ai_enablment_business_matrix = sp["3"]["ai_enablment_business_matrix"],
                                                                        sample_tech_quad_ip_1 = sp["3"]["sample_tech_quad_ip_1"],
                                                                        sample_tech_quad_op_1 = sp["3"]["sample_tech_quad_op_1"]
                                                                        )
        tech_quad_op = gut.get_gpt_model_response(p_3_1_q, m, j)
        tech_quad.update({ k : tech_quad_op})

    return tech_quad

def get_enablement_route(tech_reasoning_json):
    
    m, j = gut.initialize_gpt_models()
    final_result = {}
    for k, v in tech_reasoning_json.items():

        p_3_2_r = PromptTemplate.from_template(sp["3"]["get_route"]).format( enablement_route_instructions = sp["3"]["enablement_route_instructions"], 
                                                                        persona = sp["business_context"]["businessContext"]["persona"],
                                                                        application = v,
                                                                        dsb_instructions = sp["3"]["dsb_instructions"],
                                                                        list_of_gai = sp["3"]["list_of_gai"],
                                                                        sample_tech_en_op_2 = sp["3"]["sample_tech_en_op_2"]
                                                                        )

        
        final_op = gut.get_gpt_model_response(p_3_2_r, m, j)
        v.update(final_op)
        final_result.update({ k : v})
    return final_result

# Function 1: Save data to a JSON file
def save_to_json(path: str, filename: str, data: dict):
    full_path = os.path.join(path, filename)
    try:
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, 'w') as file:
            json.dump(data, file, indent=2)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving file: {str(e)}")

# Function 2: Read data from a JSON file
def read_from_json(path: str, filename: str) -> tuple[dict, int, str]:
    full_path = os.path.join(path, filename)
    try:
        with open(full_path, 'r') as file:
            return json.load(file), 200, ""
    except FileNotFoundError:
        return {}, 404, "File not found"
    except json.JSONDecodeError:
        return {}, 400, "Invalid JSON file"
    except Exception as e:
        return {}, 500, f"Error reading file: {str(e)}"
