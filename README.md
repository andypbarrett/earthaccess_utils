# earthaccess_utils

A simple set of utilities to print the structure of the nested dictionary
returned by `earthaccess.search_datasets` and `earthaccess.search_data`.


## Install

```
pip install https://github.com/andypbarrett/earthaccess_utils.git
```

## Quickstart


Import `earthaccess` and `earthaccess_utils`

```python
import earthaccess
import earthaccess_utils
```

`earthaccess.search_datasets` or `earthaccess.search_data` return a list
of results structures.  Each element of `results` is a Python `dict`.

```python
results = earthaccess.search_data(
              short_name="MOD10A1",
              count=10,
              )
```

`earthaccess_utils.print_structure` prints the nested dictionary structure with
data types.

```python
earthaccess_utils.print_structure(results[0])
```

```
meta:
  concept-type: str
  concept-id: str
  revision-id: int
  native-id: str
  collection-concept-id: str
  provider-id: str
  format: str
  revision-date: str
umm:
  TemporalExtent:
    RangeDateTime:
      BeginningDateTime: str
      EndingDateTime: str
  OrbitCalculatedSpatialDomains: [list with 1 items]
    [0]:
      OrbitNumber: int
      EquatorCrossingLongitude: float
      EquatorCrossingDateTime: str
  GranuleUR: str
  AdditionalAttributes: [list with 8 items]
    [0]:
      Name: str
      Values: [list with 1 items]
        [0]: str
    [1]:
      Name: str
      Values: [list with 1 items]
        [0]: str
  <snip>
  MeasuredParameters: [list with 2 items]
    [0]:
      ParameterName: str
      QAStats:
        QAPercentMissingData: float
        QAPercentCloudCover: float
      QAFlags:
        AutomaticQualityFlag: str
        AutomaticQualityFlagExplanation: str
        OperationalQualityFlag: str
        OperationalQualityFlagExplanation: str
        ScienceQualityFlag: str
        ScienceQualityFlagExplanation: str
    [1]:
      ParameterName: str
      QAStats:
        QAPercentMissingData: float
        QAPercentCloudCover: float
      QAFlags:
        AutomaticQualityFlag: str
        AutomaticQualityFlagExplanation: str
        ScienceQualityFlag: str
        ScienceQualityFlagExplanation: str
  SpatialExtent:
    HorizontalSpatialDomain:
      Geometry:
        GPolygons: [list with 1 items]
          [0]:
            Boundary:
              Points: [list with 5 items]
                [0]:
                  Longitude: float
                  Latitude: float
                [1]:
                  Longitude: float
                  Latitude: float
  <snip>
  ProviderDates: [list with 2 items]
    [0]:
      Date: str
      Type: str
    [1]:
      Date: str
      Type: str
  CollectionReference:
    EntryTitle: str
  PGEVersionClass:
    PGEVersion: str
  RelatedUrls: [list with 7 items]
    [0]:
      URL: str
      Type: str
      Description: str
    [1]:
      URL: str
      Type: str
      Description: str
  <snip>
  DataGranule:
    DayNightFlag: str
    Identifiers: [list with 1 items]
      [0]:
        Identifier: str
        IdentifierType: str
    ProductionDateTime: str
    ArchiveAndDistributionInformation: [list with 1 items]
      [0]:
        Name: str
        Size: float
        SizeInBytes: int
        Checksum:
          Value: str
          Algorithm: str
        SizeUnit: str
  Platforms: [list with 1 items]
    [0]:
      ShortName: str
      Instruments: [list with 1 items]
        [0]:
          ShortName: str
          ComposedOf: [list with 1 items]
            [0]:
              ShortName: str
  MetadataSpecification:
    URL: str
    Name: str
    Version: str
size: float
```

Using the `compact` keyword prints a compact version of the structure showing
the paths through the data structure to get a value.

Strings are dictionary keys and numeric types are assumed to be list indices.

```python
earthaccess_utils.print_structure(results[0], compact=True)
```

```
meta.concept-type: str
meta.concept-id: str
meta.revision-id: int
meta.native-id: str
meta.collection-concept-id: str
meta.provider-id: str
meta.format: str
meta.revision-date: str
umm.TemporalExtent.RangeDateTime.BeginningDateTime: str
umm.TemporalExtent.RangeDateTime.EndingDateTime: str
umm.OrbitCalculatedSpatialDomains: list[1]
umm.OrbitCalculatedSpatialDomains[0].OrbitNumber: int
umm.OrbitCalculatedSpatialDomains[0].EquatorCrossingLongitude: float
umm.OrbitCalculatedSpatialDomains[0].EquatorCrossingDateTime: str
umm.GranuleUR: str
umm.AdditionalAttributes: list[8]
umm.AdditionalAttributes[0].Name: str
umm.AdditionalAttributes[0].Values: list[1]
umm.AdditionalAttributes[0].Values[0]: str
umm.AdditionalAttributes[1].Name: str
umm.AdditionalAttributes[1].Values: list[1]
umm.AdditionalAttributes[1].Values[0]: str
<snip>
umm.MeasuredParameters: list[2]
umm.MeasuredParameters[0].ParameterName: str
umm.MeasuredParameters[0].QAStats.QAPercentMissingData: float
umm.MeasuredParameters[0].QAStats.QAPercentCloudCover: float
umm.MeasuredParameters[0].QAFlags.AutomaticQualityFlag: str
umm.MeasuredParameters[0].QAFlags.AutomaticQualityFlagExplanation: str
umm.MeasuredParameters[0].QAFlags.OperationalQualityFlag: str
umm.MeasuredParameters[0].QAFlags.OperationalQualityFlagExplanation: str
umm.MeasuredParameters[0].QAFlags.ScienceQualityFlag: str
umm.MeasuredParameters[0].QAFlags.ScienceQualityFlagExplanation: str
umm.MeasuredParameters[1].ParameterName: str
umm.MeasuredParameters[1].QAStats.QAPercentMissingData: float
umm.MeasuredParameters[1].QAStats.QAPercentCloudCover: float
umm.MeasuredParameters[1].QAFlags.AutomaticQualityFlag: str
umm.MeasuredParameters[1].QAFlags.AutomaticQualityFlagExplanation: str
umm.MeasuredParameters[1].QAFlags.ScienceQualityFlag: str
umm.MeasuredParameters[1].QAFlags.ScienceQualityFlagExplanation: str
umm.SpatialExtent.HorizontalSpatialDomain.Geometry.GPolygons: list[1]
umm.SpatialExtent.HorizontalSpatialDomain.Geometry.GPolygons[0].Boundary.Points: list[5]
umm.SpatialExtent.HorizontalSpatialDomain.Geometry.GPolygons[0].Boundary.Points[0].Longitude: float
umm.SpatialExtent.HorizontalSpatialDomain.Geometry.GPolygons[0].Boundary.Points[0].Latitude: float
umm.SpatialExtent.HorizontalSpatialDomain.Geometry.GPolygons[0].Boundary.Points[1].Longitude: float
umm.SpatialExtent.HorizontalSpatialDomain.Geometry.GPolygons[0].Boundary.Points[1].Latitude: float
<snip>
umm.ProviderDates: list[2]
umm.ProviderDates[0].Date: str
umm.ProviderDates[0].Type: str
umm.ProviderDates[1].Date: str
umm.ProviderDates[1].Type: str
umm.CollectionReference.EntryTitle: str
umm.PGEVersionClass.PGEVersion: str
umm.RelatedUrls: list[7]
umm.RelatedUrls[0].URL: str
umm.RelatedUrls[0].Type: str
umm.RelatedUrls[0].Description: str
umm.RelatedUrls[1].URL: str
umm.RelatedUrls[1].Type: str
<snip>
umm.DataGranule.DayNightFlag: str
umm.DataGranule.Identifiers: list[1]
umm.DataGranule.Identifiers[0].Identifier: str
umm.DataGranule.Identifiers[0].IdentifierType: str
umm.DataGranule.ProductionDateTime: str
umm.DataGranule.ArchiveAndDistributionInformation: list[1]
umm.DataGranule.ArchiveAndDistributionInformation[0].Name: str
umm.DataGranule.ArchiveAndDistributionInformation[0].Size: float
umm.DataGranule.ArchiveAndDistributionInformation[0].SizeInBytes: int
umm.DataGranule.ArchiveAndDistributionInformation[0].Checksum.Value: str
umm.DataGranule.ArchiveAndDistributionInformation[0].Checksum.Algorithm: str
umm.DataGranule.ArchiveAndDistributionInformation[0].SizeUnit: str
umm.Platforms: list[1]
umm.Platforms[0].ShortName: str
umm.Platforms[0].Instruments: list[1]
umm.Platforms[0].Instruments[0].ShortName: str
umm.Platforms[0].Instruments[0].ComposedOf: list[1]
umm.Platforms[0].Instruments[0].ComposedOf[0].ShortName: str
umm.MetadataSpecification.URL: str
umm.MetadataSpecification.Name: str
umm.MetadataSpecification.Version: str
size: float
```

The compact paths can be used to retrieve values using `eathaccess_utils.get`

```python
earthaccess_utils.get(results[0], "umm.Platforms[0].ShortName")
'Terra'
```