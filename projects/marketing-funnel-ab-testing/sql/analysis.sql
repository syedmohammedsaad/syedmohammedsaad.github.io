-- PostgreSQL analysis. Load CSV into a table named marketing_funnel.
-- Funnel overview
SELECT SUM(impressions) impressions, SUM(clicks) clicks, SUM(leads) leads, SUM(purchases) purchases,
 ROUND(100.0*SUM(clicks)/NULLIF(SUM(impressions),0),2) ctr_pct,
 ROUND(100.0*SUM(leads)/NULLIF(SUM(clicks),0),2) click_to_lead_pct,
 ROUND(100.0*SUM(purchases)/NULLIF(SUM(leads),0),2) lead_to_purchase_pct,
 ROUND(100.0*SUM(purchases)/NULLIF(SUM(impressions),0),2) overall_conversion_pct
FROM marketing_funnel;

-- Channel efficiency
SELECT channel, COUNT(*) visitors, SUM(clicks) clicks, SUM(leads) leads, SUM(purchases) purchases,
 ROUND(SUM(ad_cost),2) spend, ROUND(SUM(revenue),2) revenue,
 ROUND(SUM(revenue)/NULLIF(SUM(ad_cost),0),2) roas,
 ROUND(SUM(ad_cost)/NULLIF(SUM(leads),0),2) cpl,
 ROUND(SUM(ad_cost)/NULLIF(SUM(purchases),0),2) cac
FROM marketing_funnel GROUP BY channel ORDER BY roas DESC;

-- Campaign performance
SELECT campaign, COUNT(*) visitors, SUM(purchases) purchases,
 ROUND(SUM(revenue)/NULLIF(SUM(ad_cost),0),2) roas
FROM marketing_funnel GROUP BY campaign ORDER BY roas DESC;

-- Device conversion
SELECT device, COUNT(*) visitors, SUM(purchases) purchases,
 ROUND(100.0*SUM(purchases)/NULLIF(COUNT(*),0),2) purchase_conversion_pct
FROM marketing_funnel GROUP BY device ORDER BY purchase_conversion_pct DESC;

-- A/B test descriptive comparison
SELECT variant, COUNT(*) visitors, SUM(clicks) clicks, SUM(purchases) purchases,
 ROUND(100.0*SUM(clicks)/NULLIF(COUNT(*),0),2) click_rate_pct,
 ROUND(100.0*SUM(purchases)/NULLIF(COUNT(*),0),2) purchase_rate_pct
FROM marketing_funnel GROUP BY variant ORDER BY variant;
