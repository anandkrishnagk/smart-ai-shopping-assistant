"""
CONTEXT DATA - All customer details, products, and knowledge base
Single file containing all data for RAG system
"""

# CUSTOMER PROFILES WITH DETAILED CONTEXT
CUSTOMERS = {
    'anand': {
        'name': 'Anand Kumar',
        'age': 28,
        'health_conditions': ['diabetes', 'high_blood_pressure'],
        'allergies': ['peanuts', 'shellfish'],
        'dietary_preferences': ['vegetarian', 'low-sugar', 'organic'],
        'fitness_goals': ['weight_management', 'blood_sugar_control'],
        'budget_range': 'moderate',
        'shopping_frequency': 'weekly',
        'favorite_brands': ['organic_valley', 'whole_foods', 'nature_made'],
        'purchase_history': {
            'frequently_bought': ['apple', 'banana', 'bottle', 'yogurt', 'almonds'],
            'avoided_items': ['donut', 'cake', 'candy', 'soda'],
            'last_purchases': ['apple', 'bottle', 'greek_yogurt', 'almonds'],
            'total_spent_last_month': 245.50
        },
        'preferences': {
            'meal_times': ['breakfast_7am', 'lunch_1pm', 'dinner_7pm'],
            'snack_preferences': 'nuts_and_fruits',
            'cooking_style': 'home_cooked_meals',
            'portion_control': 'small_frequent_meals'
        }
    },
    
    'priya': {
        'name': 'Priya Sharma',
        'age': 25,
        'health_conditions': ['fitness_enthusiast', 'muscle_building'],
        'allergies': ['dairy'],
        'dietary_preferences': ['high_protein', 'gluten_free', 'organic'],
        'fitness_goals': ['muscle_gain', 'athletic_performance'],
        'budget_range': 'high',
        'shopping_frequency': 'twice_weekly',
        'favorite_brands': ['optimum_nutrition', 'quest', 'organic_muscle'],
        'purchase_history': {
            'frequently_bought': ['protein_bar', 'banana', 'chicken', 'quinoa', 'almonds'],
            'avoided_items': ['dairy_products', 'processed_foods'],
            'last_purchases': ['protein_powder', 'banana', 'quinoa', 'chicken_breast'],
            'total_spent_last_month': 380.75
        },
        'preferences': {
            'meal_times': ['pre_workout_6am', 'post_workout_8am', 'lunch_1pm', 'dinner_8pm'],
            'snack_preferences': 'protein_rich_snacks',
            'cooking_style': 'meal_prep_focused',
            'portion_control': 'high_protein_portions'
        }
    },
    
    'john': {
        'name': 'John Smith',
        'age': 35,
        'health_conditions': ['busy_lifestyle', 'stress_management'],
        'allergies': [],
        'dietary_preferences': ['convenience', 'balanced_nutrition'],
        'fitness_goals': ['general_health', 'energy_boost'],
        'budget_range': 'moderate',
        'shopping_frequency': 'monthly',
        'favorite_brands': ['healthy_choice', 'lean_cuisine', 'nature_valley'],
        'purchase_history': {
            'frequently_bought': ['sandwich', 'coffee', 'energy_bar', 'salad'],
            'avoided_items': ['time_consuming_prep'],
            'last_purchases': ['ready_meals', 'coffee', 'energy_bars'],
            'total_spent_last_month': 195.25
        },
        'preferences': {
            'meal_times': ['quick_breakfast', 'working_lunch', 'family_dinner'],
            'snack_preferences': 'grab_and_go',
            'cooking_style': 'minimal_prep',
            'portion_control': 'standard_portions'
        }
    }
}

# COMPREHENSIVE PRODUCT DATABASE
PRODUCTS = {
    # FRUITS
    'apple': {
        'name': 'Fresh Apple',
        'category': 'fruits',
        'price': 0.99,
        'nutrition': {
            'calories_per_100g': 52,
            'sugar_content': 'low',
            'fiber': 'high',
            'glycemic_index': 'low',
            'vitamins': ['vitamin_c', 'potassium']
        },
        'health_benefits': ['blood_sugar_control', 'heart_health', 'digestive_health'],
        'suitable_for': ['diabetic', 'weight_loss', 'general_health'],
        'alternatives': ['pear', 'berries', 'orange'],
        'best_time_to_eat': ['morning', 'snack'],
        'storage': 'refrigerate_for_freshness',
        'organic_available': True
    },
    
    'banana': {
        'name': 'Fresh Banana',
        'category': 'fruits',
        'price': 1.29,
        'nutrition': {
            'calories_per_100g': 89,
            'sugar_content': 'moderate',
            'fiber': 'moderate',
            'glycemic_index': 'moderate',
            'vitamins': ['potassium', 'vitamin_b6', 'vitamin_c']
        },
        'health_benefits': ['energy_boost', 'muscle_recovery', 'heart_health'],
        'suitable_for': ['athletes', 'pre_workout', 'post_workout'],
        'alternatives': ['apple', 'berries', 'dates'],
        'best_time_to_eat': ['pre_workout', 'post_workout', 'morning'],
        'storage': 'room_temperature',
        'organic_available': True
    },
    
    'orange': {
        'name': 'Fresh Orange',
        'category': 'fruits',
        'price': 0.89,
        'nutrition': {
            'calories_per_100g': 47,
            'sugar_content': 'moderate',
            'fiber': 'moderate',
            'glycemic_index': 'low',
            'vitamins': ['vitamin_c', 'folate', 'potassium']
        },
        'health_benefits': ['immune_support', 'skin_health', 'antioxidants'],
        'suitable_for': ['immune_boost', 'general_health', 'vitamin_c'],
        'alternatives': ['grapefruit', 'kiwi', 'berries'],
        'best_time_to_eat': ['morning', 'snack'],
        'storage': 'room_temperature_or_refrigerate',
        'organic_available': True
    },
    
    # BEVERAGES
    'bottle': {
        'name': 'Water Bottle',
        'category': 'beverages',
        'price': 2.99,
        'nutrition': {
            'calories_per_100ml': 0,
            'sugar_content': 'none',
            'additives': 'none',
            'minerals': 'natural_minerals'
        },
        'health_benefits': ['hydration', 'metabolism_support', 'detox'],
        'suitable_for': ['everyone', 'diabetic', 'fitness', 'general_health'],
        'alternatives': ['coconut_water', 'herbal_tea', 'sparkling_water'],
        'best_time_to_drink': ['throughout_day', 'pre_workout', 'post_workout'],
        'storage': 'cool_dry_place',
        'organic_available': False
    },
    
    'cup': {
        'name': 'Coffee Cup',
        'category': 'beverages',
        'price': 1.49,
        'nutrition': {
            'calories_per_cup': 5,
            'caffeine_content': 'high',
            'antioxidants': 'high',
            'sugar_content': 'none_black'
        },
        'health_benefits': ['energy_boost', 'mental_alertness', 'antioxidants'],
        'suitable_for': ['energy_boost', 'morning_routine', 'pre_workout'],
        'alternatives': ['green_tea', 'matcha', 'herbal_tea'],
        'best_time_to_drink': ['morning', 'pre_workout'],
        'storage': 'airtight_container',
        'organic_available': True
    },
    
    'coffee': {
        'name': 'Coffee',
        'category': 'beverages',
        'price': 3.49,
        'nutrition': {
            'calories_per_cup': 5,
            'caffeine_content': 'high',
            'antioxidants': 'high',
            'sugar_content': 'none_black'
        },
        'health_benefits': ['energy_boost', 'mental_alertness', 'antioxidants'],
        'suitable_for': ['energy_boost', 'morning_routine', 'pre_workout'],
        'alternatives': ['green_tea', 'matcha', 'herbal_tea'],
        'best_time_to_drink': ['morning', 'pre_workout'],
        'storage': 'airtight_container',
        'organic_available': True
    },
    
    # SPECIAL CASES
    'person': {
        'name': 'Person Detected',
        'category': 'health_monitoring',
        'price': 0.00,
        'nutrition': {
            'calories_per_day': 2000,
            'health_status': 'monitoring',
            'activity_level': 'variable'
        },
        'health_benefits': ['health_awareness', 'personalized_guidance', 'wellness_tracking'],
        'suitable_for': ['health_monitoring', 'wellness_tracking', 'personalized_care'],
        'alternatives': ['health_apps', 'fitness_trackers', 'wellness_programs'],
        'best_time_to_use': ['daily_monitoring', 'health_checkups'],
        'storage': 'personal_health_data',
        'organic_available': False
    },
    
    'cell phone': {
        'name': 'Mobile Phone',
        'category': 'electronics',
        'price': 299.99,
        'nutrition': {
            'screen_time': 'monitor_usage',
            'blue_light': 'potential_concern',
            'radiation': 'low_levels'
        },
        'health_benefits': ['communication', 'emergency_access', 'health_apps'],
        'suitable_for': ['communication', 'health_tracking', 'emergency_use'],
        'alternatives': ['landline', 'smartwatch', 'tablet'],
        'best_time_to_use': ['moderate_usage', 'avoid_before_sleep'],
        'storage': 'secure_location',
        'organic_available': False
    },
    
    # SNACKS & PROCESSED FOODS
    'donut': {
        'name': 'Glazed Donut',
        'category': 'snacks',
        'price': 1.99,
        'nutrition': {
            'calories_per_piece': 260,
            'sugar_content': 'very_high',
            'trans_fats': 'present',
            'glycemic_index': 'high',
            'fiber': 'very_low'
        },
        'health_concerns': ['blood_sugar_spike', 'weight_gain', 'heart_health'],
        'not_suitable_for': ['diabetic', 'weight_loss', 'heart_conditions'],
        'alternatives': ['apple', 'nuts', 'yogurt', 'protein_bar'],
        'best_time_to_eat': ['occasional_treat_only'],
        'storage': 'consume_fresh',
        'organic_available': False
    },
    
    'cake': {
        'name': 'Slice of Cake',
        'category': 'desserts',
        'price': 3.99,
        'nutrition': {
            'calories_per_slice': 350,
            'sugar_content': 'very_high',
            'saturated_fats': 'high',
            'glycemic_index': 'very_high',
            'fiber': 'very_low'
        },
        'health_concerns': ['blood_sugar_spike', 'weight_gain', 'diabetes_risk'],
        'not_suitable_for': ['diabetic', 'weight_loss', 'daily_consumption'],
        'alternatives': ['fruit_salad', 'dark_chocolate', 'yogurt_with_berries'],
        'best_time_to_eat': ['special_occasions_only'],
        'storage': 'refrigerate',
        'organic_available': True
    },
    
    # HEALTHY SNACKS
    'nuts': {
        'name': 'Mixed Nuts',
        'category': 'healthy_snacks',
        'price': 4.99,
        'nutrition': {
            'calories_per_30g': 180,
            'protein': 'high',
            'healthy_fats': 'high',
            'fiber': 'high',
            'glycemic_index': 'very_low'
        },
        'health_benefits': ['heart_health', 'protein_source', 'satiety'],
        'suitable_for': ['diabetic', 'keto', 'protein_needs', 'heart_health'],
        'alternatives': ['seeds', 'protein_bar', 'cheese'],
        'best_time_to_eat': ['snack', 'pre_workout', 'between_meals'],
        'storage': 'airtight_container',
        'organic_available': True
    },
    
    'yogurt': {
        'name': 'Greek Yogurt',
        'category': 'dairy',
        'price': 2.49,
        'nutrition': {
            'calories_per_100g': 100,
            'protein': 'very_high',
            'probiotics': 'present',
            'sugar_content': 'low_plain',
            'calcium': 'high'
        },
        'health_benefits': ['digestive_health', 'protein_source', 'bone_health'],
        'suitable_for': ['protein_needs', 'digestive_health', 'weight_management'],
        'alternatives': ['cottage_cheese', 'protein_shake', 'kefir'],
        'best_time_to_eat': ['breakfast', 'post_workout', 'snack'],
        'storage': 'refrigerate',
        'organic_available': True
    }
}

# HEALTH CONDITION SPECIFIC RECOMMENDATIONS
HEALTH_RECOMMENDATIONS = {
    'diabetes': {
        'recommended_foods': ['apple', 'nuts', 'yogurt', 'bottle'],
        'foods_to_avoid': ['donut', 'cake', 'candy', 'soda'],
        'key_nutrients': ['fiber', 'protein', 'healthy_fats'],
        'meal_timing': 'small_frequent_meals',
        'glycemic_focus': 'low_glycemic_index_foods'
    },
    
    'fitness_enthusiast': {
        'recommended_foods': ['banana', 'nuts', 'yogurt', 'protein_bar'],
        'foods_to_avoid': ['processed_foods', 'high_sugar_snacks'],
        'key_nutrients': ['protein', 'complex_carbs', 'electrolytes'],
        'meal_timing': 'pre_and_post_workout_nutrition',
        'performance_focus': 'energy_and_recovery'
    },
    
    'heart_health': {
        'recommended_foods': ['apple', 'nuts', 'bottle', 'oats'],
        'foods_to_avoid': ['trans_fats', 'high_sodium', 'processed_meats'],
        'key_nutrients': ['omega_3', 'fiber', 'potassium'],
        'meal_timing': 'regular_balanced_meals',
        'cardiovascular_focus': 'cholesterol_and_blood_pressure'
    }
}

# CONTEXTUAL SHOPPING SCENARIOS
SHOPPING_CONTEXTS = {
    'morning_rush': {
        'time_constraint': 'high',
        'recommended_items': ['banana', 'coffee', 'yogurt', 'nuts'],
        'avoid_items': ['time_consuming_prep'],
        'message_tone': 'quick_and_energizing'
    },
    
    'post_workout': {
        'nutrition_focus': 'recovery',
        'recommended_items': ['banana', 'yogurt', 'protein_bar', 'bottle'],
        'avoid_items': ['heavy_meals', 'high_fat_foods'],
        'message_tone': 'recovery_focused'
    },
    
    'evening_snack': {
        'time_of_day': 'evening',
        'recommended_items': ['apple', 'nuts', 'herbal_tea'],
        'avoid_items': ['caffeine', 'heavy_meals', 'high_sugar'],
        'message_tone': 'light_and_calming'
    },
    
    'meal_prep': {
        'planning_focus': 'weekly',
        'recommended_items': ['bulk_proteins', 'vegetables', 'grains'],
        'avoid_items': ['perishable_items', 'single_serving'],
        'message_tone': 'planning_and_efficiency'
    }
}

# SEASONAL AND PROMOTIONAL DATA
SEASONAL_INFO = {
    'current_season': 'spring',
    'seasonal_recommendations': {
        'spring': ['fresh_fruits', 'lighter_meals', 'detox_foods'],
        'summer': ['hydrating_foods', 'fresh_produce', 'cooling_foods'],
        'fall': ['warming_foods', 'immune_boosting', 'comfort_foods'],
        'winter': ['vitamin_d_foods', 'warming_spices', 'hearty_meals']
    },
    'current_promotions': {
        'organic_fruits': '20_percent_off',
        'protein_products': 'buy_2_get_1_free',
        'healthy_snacks': '15_percent_off'
    }
}

# ALTERNATIVE SUGGESTIONS DATABASE
ALTERNATIVES_DATABASE = {
    'sugar_cravings': {
        'instead_of': ['donut', 'cake', 'candy'],
        'try_this': ['apple_with_almond_butter', 'berries_with_yogurt', 'dark_chocolate'],
        'reason': 'satisfies_sweetness_without_blood_sugar_spike'
    },
    
    'energy_boost': {
        'instead_of': ['energy_drinks', 'coffee_with_sugar'],
        'try_this': ['banana', 'nuts', 'green_tea'],
        'reason': 'sustained_energy_without_crash'
    },
    
    'protein_needs': {
        'instead_of': ['processed_protein_bars'],
        'try_this': ['greek_yogurt', 'nuts', 'hard_boiled_eggs'],
        'reason': 'natural_protein_with_additional_nutrients'
    },
    
    'hydration': {
        'instead_of': ['sugary_drinks', 'soda'],
        'try_this': ['water', 'coconut_water', 'herbal_tea'],
        'reason': 'pure_hydration_without_empty_calories'
    }
}

def get_customer_context(customer_name):
    """Get complete customer context for RAG system"""
    return CUSTOMERS.get(customer_name.lower(), None)

def get_product_details(product_name):
    """Get detailed product information"""
    return PRODUCTS.get(product_name.lower(), None)

def get_health_recommendations(health_condition):
    """Get recommendations based on health condition"""
    return HEALTH_RECOMMENDATIONS.get(health_condition.lower(), None)

def get_alternatives(product_name):
    """Get alternative suggestions for a product"""
    product_info = PRODUCTS.get(product_name.lower(), {})
    return product_info.get('alternatives', [])

def get_shopping_context(context_type):
    """Get contextual shopping information"""
    return SHOPPING_CONTEXTS.get(context_type.lower(), None)