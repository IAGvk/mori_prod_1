import json


def convert_json_to_opps_list(opp_json):
    opps_list = [{"name": value["value_area"], "opportunities": value["opportunities_identified"]} for value in opp_json.values()]
    # with open("./jsons/output/opportunities.json", "w") as f3:
    #     json.dump(opps_list, f3)

    return opps_list

def convert_apps_list_json(selected_apps_list):
    
    result = {str(i+1): selected_apps_list[i] for i in range(len(selected_apps_list))}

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