sp = {
"1" : {
        "value_areas" : {
                'Operational Efficiency': {'Description': 'performing current workflows with less cost, more accuracy'},
                'Customer Value': {'Description': 'improving customer experience, customer service, and increasing personalisation'},
                'Competitive Advantage': {'Description': 'new products and services that differentiate from competitors'},
                'Decision Intelligence And Reporting': {'Description': 'support strategic choices with data-driven insights and creation of reporting'},
                'Technology Effectiveness': {'Description': 'accelerating the creation and maintenance of software and IT infrastructure by developing code, test scripts, insights'},
                'Creative Design': {'Description': 'supporting the creation and consistency of visual and creative elements'},
                'Strategic Planning And Risk Management': {'Description': 'enhancing the ability to anticipate and prepare for scenarios and potential risks'},
                'Team Satisfaction And Effectiveness': {'Description': 'team communications, knowledge management, onboarding, training team'}
                }, 
        "get_value_areas" : """
                As an Australia-first strategy planner, your aim is to develop an AI focussed implementation strategy for the following persona : {persona} for the business vertical : {businessVertical}
                Consider the various components of the current strategy as submitted : 
                {business_context}
                
                Identify which of the following value areas can be focussed upon during the implementation of the above startegy : 
                {value_areas}

                Strictly return a json of value areas identified.
                for example: {{"strategy_linked_value_areas" : [ 'CustomerValue', 'DecisionIntelligenceAndReporting', 'CreativeDesign' ] }}
                """,
        "example_opps" : {
                "1": 
                {'value_area': 'Operational Efficiency',
                'opportunities_identified': ['Implement AI-driven predictive maintenance systems to preemptively address IT infrastructure issues, reducing downtime and maintenance costs.',
                'Adopt AI-powered automation to streamline claims processing, enhancing speed and accuracy while reducing operational expenses.']
                },
                "2": 
                {'value_area': 'Strategic Planning And Risk Management',
                'opportunities_identified': ['Develop AI models to forecast market trends and customer behavior, providing actionable insights for strategic planning.',
                'Integrate AI into risk management frameworks to identify and assess potential risks in real-time, enabling proactive mitigation strategies.']
                },
                "3": 
                {'value_area': 'Decision Intelligence And Reporting',
                'opportunities_identified': ['Leverage AI to create dynamic, real-time dashboards that provide insights into engineering team backlogs and productivity metrics.',
                'Use AI-driven analytics to monitor and report on technology adoption, ensuring alignment with governance and strategic objectives.',]
                },
                "4": 
                {'value_area': 'Technology Effectiveness',
                'opportunities_identified': ['Apply AI to automate the review and update of technology controls, ensuring compliance with evolving standards.',
                'Enhance software development and IT operations with AI-powered code analysis and test automation, accelerating delivery and improving quality.']
                }
                },
        "get_opportunities" : """
                As an strategy assistant, your aim is to help develop an AI focussed implementation for persona - {persona} of business vertical - {businessVertical}, in a leading Australian Insurance Group that has multiple departments and teams.
                
                The aim is to identify and work on AI-based opportunities in the identified value_areas as follows: {value_area_with_examples} 
                Examples are provided in each value area, to help you align your AI based opportunities for above persona. 
                
                Generate two opportunity statements on how AI can be utilised to drive value for each of the identified value areas in context of examples collected.
                Use the focus areas and their metrics as a reference for creating opportunities specific to the business context:{businessContext}
                Here's a sample output of opportunity json :
                {example_opps}

                Ensure the output is strictly list of json as shown in sample, with 2 opportunities for each value area.
                """

        },
"2" : {
        "responsible_use_guidelines":{
                "base_need": "Setting the Course – Balancing near term and long term opportunities for AI use in your plan",
                "AI Responsible Use": {
                "Parameters" : { "y-axis" : "Risk & Complexity - As we move from first to last application type, we see an increase in the risk as well as complexity of the application",
                                "x-axis" : "Impact -  As we move from the first to last application type we see an increase in the Impact of the application on the organisation"}, 
                "Application Types": {
                        "Personal Assistants": "ChatGPT or coding assistants like MS Copilot, assisting and providing advice to a worker.",
                        "Content Workers": "Automated document review, draft content generation, multi-media review and translation. Augmenting human work processes",
                        "Customer Service Delivery": "Content generation, directly served to consumer. Chatbots, voice-bots, Q&A bots, email bots.",
                        "Triage, Review & Risk Assessment": "Claims, complaints, fraud triage, case summarisation, underwriting & claim decisions, risk & legal",
                        "End-to-End Decisioning": "End-to-end complaint handling, fraud case handling, claim review and decisioning.",
                        "Connected Knowledge": "Unstructured data and models forming the basis of operations",
                        },
                "Transformation on time and usage basis": {
                        "Horizon 1: FY24-FY26": "Everyday Use - Everyday AI is focused on Individual productivity. It enables workers to do what they already do faster and more efficiently.",
                        "Horizon 2: FY25-27": "Augmentation - Making recommendations or insights on a specific processes, it knows what steps to take next, provides insights but generally follows what we do today.",
                        "Horizon 3: FY26-30": "Transformation - AI First Company. We find completely new business models and ways to operate. It doesn't just make us faster or better. Either it creates new results, or it creates new ways to create new results.",
                        }
                }
        },
        "sample_ai_use_op" : {
        'Strategy': "To responsibly use AI while executing the implementations outlined in the strategy of Executive Manager for 'Integration, API & Services' , we need to consider the applications that can be created based on their position in the Risk & Complexity vs Impact graph and determine their Horizon classification based on timelines and effort for implementation.",
        'applications': [{
            'value_area_name' : "Operational Efficiency",
            'category_name': 'Personal Assistants',
           'riskComplexity': 'Low Risk & Complexity',
           'impact': 'Low Impact',
           'description': 'AI-powered chatbots for internal use to assist employees with integration-related queries. They can provide quick answers to common queries and improve team efficiency for integration workloads.',
            'horizonClassification': 'Horizon 1 (FY24-FY26)',
            'ai_use_class' : 'Everyday Use'
        },        
          {
            'value_area_name' : "Technology Effectiveness",
            'category_name': 'Content Workers',
           'riskComplexity': 'Low to Medium Risk & Complexity',
           'impact': 'Medium Impact',
           'description': 'Automated document review and content generation tools for creating and maintaining API documentation and integration standards. Allows for quicker document creation and automating repetitive tasks which are otherwise ignored by developers leading to knowledge bottlenecks.',
            'horizonClassification': 'Horizon 1 (FY24-FY26)'}],
            'ai_use_class' : 'Everyday Use'
    },
        "get_horizon" :"""
                Taking into account this strategy : 
                {business_context}
                Along with the previously computed AI-led value area discovery and opportunity identification:
                {opp_output}
                Determine how should AI be responsibly used while executing these identified opportunites within these value areas.
                
                Here are some guidelines mapped from a Risk vs Impact graph for understanding a structure of output. 
                {responsible_use_guidelines}

                The two primary aims are :
                1) To identify what kind of applications can be created, for implementing the identified opportunities, based on where they may lie in the Risk & Complexity vs Impact graph
                2) To determine, for each of the suggested type of application, what would be its Horizon classification based on timelines and effort for implementation 

                Here's a sample output json :
                {sample_ai_use_op}

                Strictly return a json in the format as provided in the sample output. Provide top two application suggestions, per value area. Target feasible and easily implementable options first.
                """,
        "info_exposure_vs_sensitivity_rating" : {
                "title": "Risk Rating for Using Specific Type of Information vs How it is Used with AI Application",
                "data": [
                        {
                        "type_of_information": "Public",
                        "prompt_only": 1,
                        "document_upload": 1,
                        "training_tuning": 1
                        },
                        {
                        "type_of_information": "Internal",
                        "prompt_only": 2,
                        "document_upload": 3,
                        "training_tuning": 4
                        },
                        {
                        "type_of_information": "Protected",
                        "prompt_only": 3,
                        "document_upload": 4,
                        "training_tuning": 5
                        },
                        {
                        "type_of_information": "Highly Protected",
                        "prompt_only": 4,
                        "document_upload": 5,
                        "training_tuning": 5
                        }
                ]
                },
        "complexity_of_use_vs_type_of_application" : {
                "title": "Level of Specialisation of Usage vs Type of Application",
                "data": [
                        {
                        "level_of_specialisation": "Individual : General/Expert Human in the Loop",
                        "internal_or_non_material_applications": 1,
                        "external_or_material_insurance_operations": 2
                        },
                        {
                        "level_of_specialisation": "Process Augmentation : Expert in the Loop",
                        "internal_or_non_material_applications": 2,
                        "external_or_material_insurance_operations": 4
                        },
                        {
                        "level_of_specialisation": "Process Intelligence : AI First",
                        "internal_or_non_material_applications": 3,
                        "external_or_material_insurance_operations": 5
                        }
                ]
                },
        "sample_ai_use_op_2" : {
                        'strategy': "To responsibly use AI while executing the implementations outlined in the strategy of Executive Manager for 'Integration, API & Services' , we need to consider the applications that can be created based on their position in the Risk & Complexity vs Impact graph and determine their Horizon classification based on timelines and effort for implementation.",
                        'applications': [{
                                'value_area_name' : "Operational Efficiency",
                                'category_name': 'Content Workers',
                                'riskComplexity': 'Low Risk & Complexity',
                                'impact': 'Medium Impact',
                                'description': 'Automated document review and content generation tools for creating and maintaining API documentation and integration standards.',
                                'horizonClassification': 'Horizon 1 (FY24-FY26)',
                                'ai_use_class' : 'Everyday Use',
                                'risks' : {
                                        "infoExposure": "Document Upload or Training/Tuning tasks",
                                        "infoSensitivity": "Internal",
                                        "level_of_specialisation_interaction": "Process Augmentation with Expert in the Loop",
                                        "app_operation" : "Internal or Non-material Applications",
                                        "riskRating": [2,2],
                                        "reasoning" : "detailed reasoning why this app is rated this risk rating"}
                                },        
                                {
                                'value_area_name' : "Customer Value",
                                'category_name': 'Customer Service Delivery',
                                'riskComplexity': 'Low to Medium Risk & Complexity',
                                'impact': 'Medium Impact',
                                'description': 'Email bot for sending downtime emails and query resolutions to customers around Integration and API services incidents.',
                                'horizonClassification': 'Horizon 1 (FY24-FY26)',
                                'ai_use_class' : 'Everyday Use',
                                'risks' : {
                                        "infoExposure": "Document Upload or Training/Tuning tasks",
                                        "infoSensitivity": "Protected",
                                        "level_of_specialisation_interaction": "Process Intelligence with AI First",
                                        "app_operation" : "External or Material Insurance Operations",
                                        "riskRating": [3,5],
                                        "reasoning" : "reason why this app is rated such"}
                                },
                                {
                                'value_area_name': 'Technology Effectiveness',
                                'category_name': 'End-to-End Decisioning',
                                'riskComplexity': 'High Risk & Complexity',
                                'impact': 'High Impact',
                                'description': 'Incorporate AI into IT service management for predictive incident prioritization in engineering operations.',
                                'horizonClassification': 'Horizon 3 (FY26-30)',
                                'ai_use_class': 'Transformation',
                                'risks': {'infoExposure': 'Training/Tuning',
                                        'infoSensitivity': 'Highly Protected',
                                        'level_of_specialisation_interaction': 'Process Intelligence : AI First',
                                        'app_operation': 'External or Material Insurance Operations',
                                        'riskRating': [5,5],
                                        'reasoning': 'The application uses highly protected information for AI training and is critical to operations, thus it has the highest risk rating.'}
                                }]
                },
        "sample_ai_use_op_2_2" : {
                        'strategy': "To responsibly use AI while executing the implementations outlined in the strategy of Executive Manager for 'Integration, API & Services' , we need to consider the risk rating, info sensitivity, info exposure, level_of_specialisation_interaction, category of app_operationas well the reasoning for this risk, that can be estimated based on their Risk complexity, Impact in the Risk & Complexity vs Impact graph, Horizon classification and app category provided.",
                        'applications': [{
                                'value_area_name' : "Operational Efficiency",
                                'category_name': 'Content Workers',
                                'riskComplexity': 'Low Risk & Complexity',
                                'impact': 'Medium Impact',
                                'description': 'Automated document review and content generation tools for creating and maintaining API documentation and integration standards.',
                                'horizonClassification': 'Horizon 1 (FY24-FY26)',
                                'ai_use_class' : 'Everyday Use',
                                'risks' : {
                                        "infoExposure": "Document Upload or Training/Tuning tasks",
                                        "infoSensitivity": "Internal",
                                        "level_of_specialisation_interaction": "Process Augmentation with Expert in the Loop",
                                        "app_operation" : "Internal or Non-material Applications",
                                        "riskRating": [2,2],
                                        "reasoning" : "detailed reasoning why this app is rated this risk rating"}
                                }]
                },
        "get_risks" : """Consider the following Responsible Use recommendations provided earlier << {ai_use_applications}>>
                Passing them through the following two matrices for :-
                1)Information Exposure vs Sensitivity Rating : <<{info_exposure_vs_sensitivity_rating}>> 
                2)Level of Specialisation-Interaction vs Type of Application-Operations : <<{complexity_of_use_vs_type_of_application}>> 

                Add the relevant Risk rating for both these segments for each of the suggested applications for each value area in the input. 

                Here's a reference sample output json:
                {sample_ai_use_op_2}

                Ensure the output json follows the format provided in the sample output json
                """       
    },
"3" : {
        "get_quad" : """
        """
},
"4" : {
    "get_format_prompt" : """Take into account the following instructions : {special_instruction}
                Evaluate the available input <<{previous_output}>> against the sample output format <<{expected_sample_op}>>.
                1) Ensure all keys in the expected output dictionary are present in the input. 
                If absent, add the key and the relevant value for the same in the final output returned.
                2) Ensure no extra keys are present in the input, except for the ones required in the expected output dictionary.
                If present, remove the unnecessary keys and only keep the relevant keys in the final output dictionary. 
                3) If there is no mismatch of keys, ensure that the formatting of the json is correct and a valid json is available at the output. 
                4) If input is in the expected output format, with no keys mismatch and no json formating errors, then return the input json as the output json, with no change. 
                """
        }
}