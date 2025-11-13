<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform">

    <xsl:output method="text" encoding="UTF-8"/>

    <xsl:template match="/musicCollection">
        <xsl:text>Музыкальные альбомы</xsl:text>
        <xsl:text>&#10;====================&#10;&#10;</xsl:text>
        <xsl:for-each select="album">
            <xsl:text>Альбом: </xsl:text>
            <xsl:value-of select="title"/>
            <xsl:text>&#10;</xsl:text>
            <xsl:text>Жанры: </xsl:text>
            <xsl:for-each select="genres/genre">
                <xsl:value-of select="."/>
                <xsl:if test="position() != last()">
                    <xsl:text>, </xsl:text>
                </xsl:if>
            </xsl:for-each>
            <xsl:text>&#10;Исполнители: </xsl:text>
            <xsl:for-each select="artists/artist">
                <xsl:value-of select="."/>
                <xsl:if test="position() != last()">
                    <xsl:text>, </xsl:text>
                </xsl:if>
            </xsl:for-each>
            <xsl:text>&#10;Дата выхода: </xsl:text>
            <xsl:value-of select="releaseDate"/>
            <xsl:text>&#10;Возрастное ограничение: </xsl:text>
            <xsl:value-of select="ageRating"/>
            <xsl:text>&#10;Треки:&#10;</xsl:text>
            <xsl:for-each select="tracks/track">
                <xsl:text></xsl:text>
                <xsl:value-of select="@number"/>
                <xsl:text>. </xsl:text>
                <xsl:value-of select="title"/>
                <xsl:text> (</xsl:text>
                <xsl:value-of select="duration"/>
                <xsl:text>)&#10;</xsl:text>
            </xsl:for-each>
            <xsl:text>&#10;--------------------&#10;&#10;</xsl:text>
        </xsl:for-each>
    </xsl:template>

</xsl:stylesheet>
