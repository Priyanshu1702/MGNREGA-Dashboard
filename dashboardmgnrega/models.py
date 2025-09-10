from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class NatureOfWork(db.Model):
    __tablename__ = "tbl_nature_of_works"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)


class MasterCategory(db.Model):
    __tablename__ = "tbl_master_categories"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)


class MajorScheduledCategory(db.Model):
    __tablename__ = "tbl_major_scheduled_categories"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)


class BeneficiaryType(db.Model):
    __tablename__ = "tbl_beneficiary_types"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)


class ActivityType(db.Model):
    __tablename__ = "tbl_activity_types"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)


class WorkType(db.Model):
    __tablename__ = "tbl_work_types"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)


class Slope(db.Model):
    __tablename__ = "tbl_slopes"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)


class WaterThematic(db.Model):
    __tablename__ = "tbl_water_thematics"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)


class Thematic(db.Model):
    __tablename__ = "tbl_thematics"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)


class PermissibleWork(db.Model):
    __tablename__ = "tbl_permissible_works"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)


class GeoAsset(db.Model):
    __tablename__ = "tbl_geo_assets"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)


class ActivityList(db.Model):
    __tablename__ = "activity_list"   # match your actual table name

    id = db.Column(db.Integer, primary_key=True)

    activity_type = db.Column(db.Integer, db.ForeignKey("tbl_activity_types.id"))
    beneficiary_type = db.Column(db.Integer, db.ForeignKey("tbl_beneficiary_types.id"))
    geo_asset = db.Column(db.Integer, db.ForeignKey("tbl_geo_assets.id"))
    major_scheduled_category = db.Column(db.Integer, db.ForeignKey("tbl_major_scheduled_categories.id"))
    master_category = db.Column(db.Integer, db.ForeignKey("tbl_master_categories.id"))
    nature_of_work = db.Column(db.Integer, db.ForeignKey("tbl_nature_of_works.id"))
    permissible_work = db.Column(db.Integer, db.ForeignKey("tbl_permissible_works.id"))
    thematic = db.Column(db.Integer, db.ForeignKey("tbl_thematics.id"))
    water_thematic = db.Column(db.Integer, db.ForeignKey("tbl_water_thematics.id"))
    work_type = db.Column(db.Integer, db.ForeignKey("tbl_work_types.id"))
    slope = db.Column(db.Integer, db.ForeignKey("tbl_slopes.id"))

    # Relationships
    activitytype = db.relationship("ActivityType", backref="activities")
    beneficiary = db.relationship("BeneficiaryType", backref="activities")
    geoasset = db.relationship("GeoAsset", backref="activities")
    majorcategory = db.relationship("MajorScheduledCategory", backref="activities")
    master_category_rel = db.relationship("MasterCategory", backref="activities")
    nature_of_work_rel = db.relationship("NatureOfWork", backref="activity_list")
    permissible = db.relationship("PermissibleWork", backref="activities")
    thematics = db.relationship("Thematic", backref="activities")
    water = db.relationship("WaterThematic", backref="activities")
    worktype = db.relationship("WorkType", backref="activities")
    slope_rel = db.relationship("Slope", backref="activities")
