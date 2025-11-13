<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform">

    <xsl:output method="text" encoding="UTF-8"/>

    <xsl:template match="/">
        <xsl:text>{&#10;  "albums": [&#10;</xsl:text>
        <xsl:for-each select="musicCollection/album">
            <xsl:text>    {&#10;</xsl:text>
            <xsl:text>      "id": "</xsl:text>
            <xsl:value-of select="@id"/>
            <xsl:text>",&#10;</xsl:text>
            <xsl:text>      "title": "</xsl:text>
            <xsl:value-of select="title"/>
            <xsl:text>",&#10;</xsl:text>

            <xsl:text>      "genres": [</xsl:text>
            <xsl:for-each select="genres/genre">
                <xsl:text>"</xsl:text>
                <xsl:value-of select="."/>
                <xsl:text>"</xsl:text>
                <xsl:if test="position() != last()">
                    <xsl:text>, </xsl:text>
                </xsl:if>
            </xsl:for-each>
            <xsl:text>],&#10;</xsl:text>

            <xsl:text>      "artists": [</xsl:text>
            <xsl:for-each select="artists/artist">
                <xsl:text>"</xsl:text>
                <xsl:value-of select="."/>
                <xsl:text>"</xsl:text>
                <xsl:if test="position() != last()">
                    <xsl:text>, </xsl:text>
                </xsl:if>
            </xsl:for-each>
            <xsl:text>],&#10;</xsl:text>

            <xsl:text>      "releaseDate": "</xsl:text>
            <xsl:value-of select="releaseDate"/>
            <xsl:text>",&#10;</xsl:text>
            <xsl:text>      "ageRating": "</xsl:text>
            <xsl:value-of select="ageRating"/>
            <xsl:text>",&#10;</xsl:text>
            
            <xsl:text>      "tracks": [</xsl:text>
            <xsl:for-each select="tracks/track">
                <xsl:text>{</xsl:text>
                <xsl:text>"number": </xsl:text>
                <xsl:value-of select="@number"/>
                <xsl:text>, </xsl:text>
                <xsl:text>"title": "</xsl:text>
                <xsl:value-of select="title"/>
                <xsl:text>", </xsl:text>
                <xsl:text>"duration": "</xsl:text>
                <xsl:value-of select="duration"/>
                <xsl:text>"}</xsl:text>
                <xsl:if test="position() != last()">
                    <xsl:text>, </xsl:text>
                </xsl:if>
            </xsl:for-each>
            <xsl:text>]&#10;</xsl:text>
            <xsl:text>    }</xsl:text>
            <xsl:if test="position() != last()">
                <xsl:text>,&#10;</xsl:text>
            </xsl:if>
        </xsl:for-each>
        <xsl:text>&#10;  ]&#10;}</xsl:text>
    </xsl:template>
</xsl:stylesheet>
