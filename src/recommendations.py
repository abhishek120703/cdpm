def get_recommendation(disease_name: str) -> str:
    """
    Returns treatment / recommendation based on predicted disease.
    Scalable design: new diseases can be added easily.
    """

    disease_name = disease_name.lower()

    # ---------------- HEALTHY ----------------
    if "healthy" in disease_name:
        return (
            "The plant is healthy.\n"
            "✔ No treatment required.\n"
            "✔ Maintain proper irrigation and nutrition.\n"
            "✔ Continue regular monitoring."
        )

    # ---------------- APPLE ----------------
    if "apple_scab" in disease_name:
        return (
            "Disease: Apple Scab\n"
            "• Use fungicides like Mancozeb or Captan.\n"
            "• Remove infected leaves.\n"
            "• Ensure proper air circulation."
        )

    if "black_rot" in disease_name and "apple" in disease_name:
        return (
            "Disease: Apple Black Rot\n"
            "• Prune infected branches.\n"
            "• Apply copper-based fungicide.\n"
            "• Avoid overhead watering."
        )

    if "cedar_apple_rust" in disease_name:
        return (
            "Disease: Cedar Apple Rust\n"
            "• Apply Myclobutanil fungicide.\n"
            "• Remove nearby cedar trees if possible.\n"
            "• Maintain proper spacing."
        )

    # ---------------- CORN ----------------
    if "corn" in disease_name or "maize" in disease_name:
        if "common_rust" in disease_name:
            return (
                "Disease: Corn Common Rust\n"
                "• Use resistant varieties.\n"
                "• Apply fungicides like Propiconazole.\n"
                "• Avoid excessive nitrogen."
            )
        if "northern_leaf_blight" in disease_name:
            return (
                "Disease: Northern Leaf Blight\n"
                "• Use crop rotation.\n"
                "• Apply Mancozeb fungicide.\n"
                "• Remove crop residue."
            )
        if "cercospora" in disease_name:
            return (
                "Disease: Cercospora Leaf Spot\n"
                "• Spray chlorothalonil.\n"
                "• Improve drainage.\n"
                "• Practice crop rotation."
            )

    # ---------------- GRAPE ----------------
    if "grape" in disease_name:
        if "black_rot" in disease_name:
            return (
                "Disease: Grape Black Rot\n"
                "• Apply Mancozeb.\n"
                "• Remove mummified fruits.\n"
                "• Ensure good sunlight exposure."
            )
        if "esca" in disease_name:
            return (
                "Disease: Esca (Black Measles)\n"
                "• Remove infected vines.\n"
                "• Avoid pruning in wet conditions.\n"
                "• No chemical cure available."
            )
        if "leaf_blight" in disease_name:
            return (
                "Disease: Grape Leaf Blight\n"
                "• Use copper fungicide.\n"
                "• Maintain vineyard hygiene."
            )

    # ---------------- POTATO ----------------
    if "potato" in disease_name:
        if "early_blight" in disease_name:
            return (
                "Disease: Potato Early Blight\n"
                "• Spray Mancozeb weekly.\n"
                "• Remove infected leaves.\n"
                "• Avoid water stress."
            )
        if "late_blight" in disease_name:
            return (
                "Disease: Potato Late Blight\n"
                "• Use Metalaxyl fungicide.\n"
                "• Destroy infected plants.\n"
                "• Ensure proper drainage."
            )

    # ---------------- TOMATO ----------------
    if "tomato" in disease_name:
        if "early_blight" in disease_name:
            return (
                "Disease: Tomato Early Blight\n"
                "• Apply copper fungicide.\n"
                "• Remove affected leaves.\n"
                "• Use mulch to prevent soil splash."
            )
        if "late_blight" in disease_name:
            return (
                "Disease: Tomato Late Blight\n"
                "• Spray Chlorothalonil.\n"
                "• Destroy infected plants.\n"
                "• Avoid humid conditions."
            )
        if "leaf_mold" in disease_name:
            return (
                "Disease: Tomato Leaf Mold\n"
                "• Improve ventilation.\n"
                "• Apply sulfur fungicide.\n"
                "• Reduce humidity."
            )
        if "septoria" in disease_name:
            return (
                "Disease: Septoria Leaf Spot\n"
                "• Use copper fungicide.\n"
                "• Remove lower infected leaves.\n"
                "• Avoid overhead watering."
            )
        if "spider_mites" in disease_name:
            return (
                "Disease: Spider Mites\n"
                "• Spray neem oil or insecticidal soap.\n"
                "• Increase humidity.\n"
                "• Remove heavily infested leaves."
            )
        if "yellow_leaf_curl" in disease_name:
            return (
                "Disease: Tomato Yellow Leaf Curl Virus\n"
                "• Control whiteflies.\n"
                "• Remove infected plants.\n"
                "• No chemical cure available."
            )
        if "mosaic_virus" in disease_name:
            return (
                "Disease: Tomato Mosaic Virus\n"
                "• Remove infected plants.\n"
                "• Disinfect tools.\n"
                "• Avoid tobacco contamination."
            )

    # ---------------- PEPPER ----------------
    if "pepper" in disease_name:
        return (
            "Disease: Pepper Bacterial Spot\n"
            "• Use copper-based bactericides.\n"
            "• Avoid overhead irrigation.\n"
            "• Use disease-free seeds."
        )

    # ---------------- DEFAULT ----------------
    return (
        "Disease detected.\n"
        "• Specific treatment not available in system.\n"
        "• Consult an agricultural expert.\n"
        "• Maintain proper crop hygiene."
    )
