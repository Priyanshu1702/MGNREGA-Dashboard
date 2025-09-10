from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from models import (
    db,
    ActivityList,
    NatureOfWork,
    MasterCategory,
    MajorScheduledCategory,
    BeneficiaryType,
    ActivityType,
    WorkType,
    Slope,
    WaterThematic,
    Thematic,
    PermissibleWork,
    GeoAsset,
)

app = Flask(__name__)

# ✅ configure your Postgres connection
app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://db_master:w24JyTn0SIEHfS@144.24.103.183:5432/MGdashboard"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


@app.route("/", methods=["GET"])
def index():
    filters = request.args
    query = ActivityList.query

    # ✅ Apply filters if provided
    if filters.get("nature_of_work"):
        ids = filters.get("nature_of_work").split(",")
        query = query.filter(ActivityList.nature_of_work.in_(ids))

    if filters.get("master_categories"):
        ids = filters.get("master_categories").split(",")
        query = query.filter(ActivityList.master_category.in_(ids))

    if filters.get("major_categories"):
        ids = filters.get("major_categories").split(",")
        query = query.filter(ActivityList.major_scheduled_category.in_(ids))

    if filters.get("beneficiary_types"):
        ids = filters.get("beneficiary_types").split(",")
        query = query.filter(ActivityList.beneficiary_type.in_(ids))

    if filters.get("activity_types"):
        ids = filters.get("activity_types").split(",")
        query = query.filter(ActivityList.activity_type.in_(ids))

    if filters.get("work_types"):
        ids = filters.get("work_types").split(",")
        query = query.filter(ActivityList.work_type.in_(ids))

    if filters.get("slopes"):
        ids = filters.get("slopes").split(",")
        query = query.filter(ActivityList.slope.in_(ids))

    if filters.get("water_thematics"):
        ids = filters.get("water_thematics").split(",")
        query = query.filter(ActivityList.water_thematic.in_(ids))

    if filters.get("thematics"):
        ids = filters.get("thematics").split(",")
        query = query.filter(ActivityList.thematic.in_(ids))

    if filters.get("permissible_works"):
        ids = filters.get("permissible_works").split(",")
        query = query.filter(ActivityList.permissible_work.in_(ids))

    if filters.get("geo_assets"):
        ids = filters.get("geo_assets").split(",")
        query = query.filter(ActivityList.geo_asset.in_(ids))

    # ✅ Run filtered query
    activities = query.all()

    # ✅ Build dropdowns
    dropdowns = {
        # --- Static dropdowns (always full list, never dynamic) ---
        "nature_of_work": NatureOfWork.query.all(),
        "slopes": Slope.query.all(),
        "water_thematics": WaterThematic.query.all(),
        "thematics": Thematic.query.all(),   # Location Specific
        "geo_assets": GeoAsset.query.all(),

        # --- Dynamic dropdowns (depend on filtered activities) ---
        "master_categories": db.session.query(MasterCategory)
            .filter(MasterCategory.id.in_([a.master_category for a in activities]))
            .all()
        if activities else MasterCategory.query.all(),

        "major_categories": db.session.query(MajorScheduledCategory)
            .filter(MajorScheduledCategory.id.in_([a.major_scheduled_category for a in activities]))
            .all()
        if activities else MajorScheduledCategory.query.all(),

        "beneficiary_types": db.session.query(BeneficiaryType)
            .filter(BeneficiaryType.id.in_([a.beneficiary_type for a in activities]))
            .all()
        if activities else BeneficiaryType.query.all(),

        "activity_types": db.session.query(ActivityType)
            .filter(ActivityType.id.in_([a.activity_type for a in activities]))
            .all()
        if activities else ActivityType.query.all(),

        "work_types": db.session.query(WorkType)
            .filter(WorkType.id.in_([a.work_type for a in activities]))
            .all()
        if activities else WorkType.query.all(),

        "permissible_works": db.session.query(PermissibleWork)
            .filter(PermissibleWork.id.in_([a.permissible_work for a in activities]))
            .all()
        if activities else PermissibleWork.query.all(),
    }

    return render_template("index.html", dropdowns=dropdowns, activities=activities)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
